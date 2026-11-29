"""Composite the Act 6 face and discovery tracks over the original painting."""

from functools import lru_cache
from pathlib import Path
from runpy import run_path

from PIL import Image, ImageChops, ImageFilter

ROOT = Path(__file__).resolve().parent
PRIOR = run_path(str(ROOT.parent / "phase6.6" / "build.py"))
BASE = PRIOR["BASE"]
SIZE, DISPLAY, COUNT, FPS = (BASE[key] for key in ("SIZE", "DISPLAY", "COUNT", "FPS"))
load_rgb, polygon, display, assert_fixed = (
    BASE[key] for key in ("load_rgb", "polygon", "display", "assert_fixed")
)
union = PRIOR["union"]
NEAREST = Image.Resampling.NEAREST
LANCZOS = Image.Resampling.LANCZOS

# Start frame, character cel, discovery cel, review label.
# One calm deliberate focus adjustment (paw-only, face locked to P0), then
# magnifying discovery bubble -> smooth one-way joyful smile (zero face jitter).
TRACK = (
    (0, "original", None, "original"),
    (22, "focus_1", None, "focus_1"),
    (27, "focus_2", None, "focus_2"),
    (47, "focus_1", None, None),
    (52, "original", None, None),
    (64, "original", "bubble_in", "bubble_in"),
    (68, "original", "bubble_show", "bubble_show"),
    (72, "joy_in", "bubble_sparkle", "joy_in"),
    (77, "joy_smile", "bubble_show", "joy_smile"),
    (95, "joy_smile", "bubble_sparkle", "bubble_sparkle"),
    (105, "joy_smile", "bubble_in", "bubble-out"),
    (110, "joy_smile", None, None),
    (117, "joy_in", None, "end-calm-smile"),
)

# Edit window is inside the cheeks, well below the hat and above the paw.
FACE = (
    (400, 421), (441, 389), (506, 380), (577, 371), (622, 384),
    (636, 420), (625, 453), (591, 476), (566, 481), (565, 506), (553, 524), (549, 532),
    (513, 531), (487, 507), (438, 498), (406, 476),
)
# Paw-only edit window for focus_1 / focus_2 so the entire head, face, glasses,
# cheeks, ears, and cap stay 100% locked to P0 with zero jitter.
PAW_ONLY = (
    (452, 628), (464, 574), (492, 536), (534, 514), (578, 514),
    (586, 558), (576, 622), (538, 646), (474, 644),
)
# Keep the microscope body to the right of the paw-contact edge strictly locked.
SCOPE_FOR_PAW = (
    (514, 675), (548, 668), (556, 645), (576, 616), (584, 578),
    (586, 550), (582, 522), (588, 510), (589, 503), (583, 495),
    (586, 484), (590, 478), (580, 461), (573, 457), (568, 450),
    (567, 441), (569, 431), (578, 423), (587, 419), (596, 422),
    (602, 428), (607, 437), (613, 447), (624, 464), (639, 464),
    (648, 471), (714, 548), (714, 573), (703, 592), (734, 595),
    (741, 624), (720, 650), (777, 671), (778, 717), (709, 734), (512, 727),
)
EDIT_BOX = (258, 216, 754, 628)
FACE_Y = {"joy_in": 0, "joy_smile": 3}
NEAR_X = {"joy_in": 4, "joy_smile": 3}
# The source eyepiece partly swallows the far eyelid. Reserve the usable
# lens interior so the smile ink can end just before the fixed ocular.
FAR_LENS = ((553, 433), (559, 426), (572, 425), (565, 435),
            (563, 445), (558, 451), (550, 445), (550, 440))
NEAR_LID = (444, 434, 492, 459)
SCOPE_EDGE = (
    (564, 428), (578, 416), (596, 418), (609, 433), (623, 452),
    (637, 469), (611, 499), (590, 532), (555, 535), (569, 512),
    (582, 502), (580, 492), (582, 480), (573, 466), (567, 461),
    (562, 452), (562, 440),
)


def focus_plates(p0, paw_matte):
    plates = {}
    for name in ("focus_1", "focus_2"):
        previous = PRIOR["PREVIOUS"]
        left, top, right, bottom = previous["ALIGN"].get(name, previous["CHARACTER_BOX"])
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        painted = Image.new("RGB", SIZE)
        painted.paste(donor.resize((right - left, bottom - top), LANCZOS), (left, top))
        plates[name] = Image.composite(painted, p0, paw_matte)
    return plates


def joy_plates(p0, matte):
    left, top, right, bottom = EDIT_BOX
    near = polygon(((0, 0), (520, 0), (520, 839), (0, 839)))
    near = near.filter(ImageFilter.GaussianBlur(6))
    plates = {}
    for name in ("joy_in", "joy_smile"):
        paint = load_rgb(ROOT / "source" / f"{name}.png")
        painted = p0.copy()
        painted.paste(paint.resize((right - left, bottom - top), LANCZOS), (left, top + FACE_Y[name]))

        # Lift out the clipped ink and re-use the near eyelid's own pencil
        # pigment at far-eye scale, tucked into the same lens.
        interior = polygon(FAR_LENS).filter(ImageFilter.GaussianBlur(0.7))
        fur = painted.crop((541, 398, 564, 425))
        cleaned = painted.copy()
        cleaned.paste(fur, (549, 424))
        painted = Image.composite(cleaned, painted, interior)

        ink = painted.crop(NEAR_LID)
        ink = ink.convert("L").point(lambda v: max(0, min(255, (142 - v) * 3)))
        ink = ink.resize((11, 9), LANCZOS)
        painted.paste((62, 33, 16), (551, 434, 562, 443), ink)
        painted = Image.composite(ImageChops.offset(painted, NEAR_X[name], 0), painted, near)
        plates[name] = Image.composite(painted, p0, matte)
    return plates


def main():
    p0 = load_rgb(BASE["AGED_SHEET"]).crop(BASE["CROP"])
    p0_display = display(p0)
    props = [polygon(BASE[name]) for name in (
        "TITLE", "DNA_AND_PLANT", "LEFT_STACK", "TUBES_AND_RACK",
        "CANDLE", "RIGHT_GLASS", "CULTURE_DISH",
    )]
    scope_paw = polygon(SCOPE_FOR_PAW)
    props.append(scope_paw)
    artwork = polygon(BASE["ART"])
    fixed_props = union(props)
    paw_matte = ImageChops.subtract(polygon(PAW_ONLY).filter(ImageFilter.GaussianBlur(4.5)),
                                    fixed_props)
    scope_face = polygon(PRIOR["MICROSCOPE"])
    face_matte = ImageChops.subtract(polygon(FACE).filter(ImageFilter.GaussianBlur(4)),
                                     union((fixed_props, scope_face, polygon(SCOPE_EDGE))))
    characters = {"original": p0, **focus_plates(p0, paw_matte), **joy_plates(p0, face_matte)}
    masks = {"original": Image.new("L", SIZE), "focus_1": paw_matte, "focus_2": paw_matte}
    masks.update({name: face_matte for name in characters if name.startswith("joy_")})
    # Same placement and texture processing as Phase 6.6, using the local originals.
    PRIOR["cue_plates"].__globals__["ROOT"] = ROOT
    cues = PRIOR["cue_plates"]()
    props_display = [display(mask, NEAREST) for mask in props]

    @lru_cache(maxsize=None)
    def render(role, cue):
        bubble = cues[cue]
        native = Image.alpha_composite(characters[role].convert("RGBA"), bubble).convert("RGB")
        allowed = union((bubble.getchannel("A"), masks[role]))
        fixed = allowed.point(lambda value: 0 if value else 255)
        fixed_display = display(fixed, NEAREST)
        preview = Image.composite(p0_display, display(native), fixed_display)
        assert_fixed(p0, native, fixed)
        assert_fixed(p0_display, preview, fixed_display)
        for prop, shown in zip(props, props_display, strict=True):
            assert_fixed(p0, native, prop)
            assert_fixed(p0_display, preview, shown)
        if cue is None:
            assert_fixed(p0, native, artwork)
            assert_fixed(p0_display, preview, display(artwork, NEAREST))
        return native, preview

    timeline = []
    ends = [step[0] for step in TRACK[1:]] + [COUNT]
    for (start, role, cue, _), end in zip(TRACK, ends, strict=True):
        timeline.extend([render(role, cue)] * (end - start))
    assert len(timeline) == COUNT
    assert timeline[0][0].tobytes() == p0.tobytes()
    assert timeline[0][1].tobytes() == p0_display.tobytes()
    assert timeline[-1] == render("joy_in", None)

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    moments = [(index, label) for index, _, _, label in TRACK if label]
    for index, label in moments:
        timeline[index][0].save(native_dir / f"{index:03}-{label}.png", optimize=True)
    frames = [preview for _, preview in timeline]
    PRIOR["export"](frames)
    PRIOR["verify_apng"](frames)
    BASE["sheet"](ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {label}", frames[index])
        for index, label in moments
    ])
    print(f"{COUNT} decoded APNG frames verified, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
