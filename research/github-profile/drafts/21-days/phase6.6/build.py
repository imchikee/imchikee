"""Composite the painted Act 6 performance and discovery cue over P0."""

from functools import lru_cache
from pathlib import Path
from runpy import run_path
import struct
import subprocess

from PIL import Image, ImageChops, ImageFilter

ROOT = Path(__file__).resolve().parent
BASE = run_path(str(ROOT.parent / "phase6.4" / "build.py"))
PREVIOUS = run_path(str(ROOT.parent / "phase6.5" / "build.py"))
SIZE, DISPLAY, COUNT, FPS = (BASE[key] for key in ("SIZE", "DISPLAY", "COUNT", "FPS"))
load_rgb, polygon, display, assert_fixed = (
    BASE[key] for key in ("load_rgb", "polygon", "display", "assert_fixed")
)
NEAREST = Image.Resampling.NEAREST
LANCZOS = Image.Resampling.LANCZOS

# Start frame, role cel, discovery cel, review label (where applicable).
TRACK = (
    (0, "original", None, "original"),
    (10, "focus_1", None, "focus_1"),
    (14, "focus_2", None, "focus_2"),
    (30, "focus_1", None, None),
    (34, "focus_2", None, None),
    (44, "focus_1", None, None),
    (48, "original", "bubble_in", "bubble_in"),
    (53, "original", "bubble_show", "bubble_show"),
    (62, "joy_in_1", "bubble_sparkle", "joy_in_1"),
    (66, "joy_in_2", "bubble_sparkle", "joy_in_2"),
    (70, "joy_smile", "bubble_show", "joy_smile"),
    (85, "joy_smile", "bubble_sparkle", "bubble_sparkle"),
    (92, "joy_breathe", "bubble_in", "bubble-out"),
    (96, "joy_breathe", None, "joy_breathe"),
    (115, "joy_smile", None, None),
    (134, "joy_smile", None, "end-joy"),
)

EAR_INK = (
    ((296, 345), (301, 322), (317, 304), (343, 295), (367, 297),
     (385, 309), (398, 327), (399, 344), (385, 361), (359, 383),
     (337, 394), (320, 389), (304, 369)),
    ((574, 276), (593, 266), (614, 267), (634, 274), (650, 292),
     (654, 314), (647, 334), (635, 347), (611, 343), (589, 332),
     (585, 313)),
)
CROWN_SHIFT = {
    "focus_1": (1, 1),
    "focus_2": (0, 0),
    "joy_in_1": (-4, -4),
    "joy_in_2": (-7, -6),
    "joy_smile": (-10, -7),
    "joy_breathe": (-10, -4),
}
LINKED_CROWN = (
    (287, 369), (291, 305), (324, 284), (351, 279), (379, 247),
    (426, 215), (442, 194), (478, 195), (527, 209), (554, 236),
    (572, 266), (606, 254), (635, 263), (661, 284), (666, 316),
    (659, 345), (649, 359), (606, 347), (551, 335), (515, 349),
    (446, 364), (392, 360), (349, 397), (290, 406),
)
# The oval eyeglass rim and the pink digits are foreground character pixels.
# Trace the visible eyepiece and silver arm around these two occlusions.
MICROSCOPE = (
    (514, 675), (543, 670), (547, 660), (546, 645), (541, 626),
    (546, 617), (558, 613), (565, 605), (568, 597), (572, 588),
    (572, 579), (573, 570), (571, 564), (566, 557), (557, 554),
    (565, 542), (576, 523), (588, 510), (589, 503), (583, 495),
    (586, 484), (590, 478), (580, 461), (573, 457), (568, 450),
    (567, 441), (569, 431), (578, 423), (587, 419), (596, 422),
    (602, 428), (607, 437), (613, 447), (624, 464), (639, 464),
    (648, 471), (714, 548), (714, 573), (703, 592), (734, 595),
    (741, 624), (720, 650), (777, 671), (778, 717), (709, 734), (512, 727),
)
# Restrict the moving drawing to the torso above the fixed laboratory foreground.
LOWER_HOLD = ((0, 616), (488, 616), (511, 625), (558, 633), (636, 631),
              (648, 562), (648, 503), (635, 479), (623, 462), (626, 440),
              (651, 411), (666, 370), (664, 339), (893, 339), (893, 839), (0, 839))
DONOR_SHIFT = {
    "joy_in_1": (26, 2),
    "joy_in_2": (16, 18),
    "joy_smile": (25, 28),
    "joy_breathe": (27, 22),
}
# P0's raised digits conceal this narrow piece of the microscope arm.
ARM_REVEAL = ((553, 547), (583, 548), (580, 621), (539, 626),
              (532, 619), (532, 595), (536, 569))
OCULAR_CLEARANCE = ((612, 412), (653, 420), (661, 479), (635, 478), (610, 462), (606, 438))
BOOK_MARGIN = ((0, 338), (277, 338), (277, 402), (302, 412), (302, 465), (313, 480),
               (313, 530), (328, 546), (329, 601), (330, 627),
               (325, 665), (0, 665))
WALL_WINDOW = ((530, 121), (668, 121), (668, 264), (550, 264), (530, 225))


def union(masks):
    merged = Image.new("L", SIZE)
    for mask in masks:
        merged = ImageChops.lighter(merged, mask)
    return merged


def pose_matte(protected):
    silhouette = polygon(BASE["HAMSTER_FULL"])
    sweep = union(ImageChops.offset(silhouette, *shift) for shift in CROWN_SHIFT.values())
    feather = sweep.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(3))
    return ImageChops.subtract(feather, protected)


def paste_focus(name):
    left, top, right, bottom = PREVIOUS["ALIGN"].get(name, PREVIOUS["CHARACTER_BOX"])
    donor = load_rgb(ROOT / "source" / f"{name}.png")
    plate = Image.new("RGB", SIZE)
    plate.paste(donor.resize((right - left, bottom - top), LANCZOS), (left, top))
    return plate


def native_donor(name):
    return load_rgb(ROOT / "source" / f"{name}.png").resize(SIZE, LANCZOS)


def character_plates(p0, matte):
    crown = polygon(LINKED_CROWN).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(3))
    rigid_ink = union(polygon(contour) for contour in (PREVIOUS["CAP_INK"], *EAR_INK))
    rigid_margin = rigid_ink.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(2))
    lower = union((polygon(LOWER_HOLD), polygon(BOOK_MARGIN)))
    joy_matte = ImageChops.multiply(matte, ImageChops.invert(lower.filter(ImageFilter.GaussianBlur(4))))
    arm = ImageChops.multiply(polygon(ARM_REVEAL).filter(ImageFilter.GaussianBlur(2)), matte)
    clean_scope = native_donor("joy_smile")
    sleeve = polygon(OCULAR_CLEARANCE).filter(ImageFilter.GaussianBlur(3))
    ocular_background = ImageChops.offset(clean_scope, -4, 0)
    clean_arm = clean_scope.point([max(0, v + shift) for shift in (-23, -16, -11) for v in range(256)])
    plates = {"original": p0}
    for name, shift in CROWN_SHIFT.items():
        if name.startswith("focus"):
            donor = paste_focus(name)
        else:
            original = load_rgb(ROOT / "source" / f"{name}.png")
            donor, anchors = BASE["register"](p0, original)
            print(f"{name} anchors: {anchors}")
            donor = ImageChops.offset(donor, *DONOR_SHIFT[name])
        translated = ImageChops.offset(p0, *shift)
        linked = Image.composite(translated, donor, ImageChops.offset(crown, *shift))
        if name in DONOR_SHIFT:
            linked = Image.composite(ocular_background, linked, sleeve)
            linked = Image.composite(clean_arm, linked, arm)
        allowed = matte
        if name in DONOR_SHIFT:
            keep_rigid = ImageChops.multiply(matte, ImageChops.offset(rigid_margin, *shift))
            allowed = ImageChops.lighter(joy_matte, keep_rigid)
        plates[name] = Image.composite(linked, p0, allowed)
        assert_fixed(translated, plates[name], ImageChops.offset(rigid_ink, *shift))
    return plates


def cue_plates():
    wall = polygon(WALL_WINDOW)
    cels = {None: Image.new("RGBA", SIZE)}
    for name, width, center in (
        ("bubble_in", 80, (604, 205)),
        ("bubble_show", 124, (604, 190)),
        ("bubble_sparkle", 124, (604, 190)),
    ):
        with Image.open(ROOT / "source" / f"{name}.png") as original:
            paint = original.convert("RGBA")
        paint.putalpha(paint.getchannel("A").point(
            lambda v: round(255 * max(0, min(1, (v - 228) / 21)))))
        left, top, right, bottom = paint.getchannel("A").getbbox()
        height = round(width * (bottom - top) / (right - left))
        paint = paint.resize((width, height), LANCZOS, box=(left, top, right, bottom))
        cel = Image.new("RGBA", SIZE)
        cel.alpha_composite(paint, (center[0] - width // 2, center[1] - height // 2))
        if name == "bubble_sparkle":
            # The flash lives inside the original ink contour and attached tail.
            show = cels["bubble_show"]
            interior = show.getchannel("A").filter(ImageFilter.MinFilter(19))
            interior = interior.filter(ImageFilter.GaussianBlur(2))
            cel = Image.composite(cel, show, interior)
            cel.putalpha(show.getchannel("A"))
        alpha = cel.getchannel("A")
        assert not ImageChops.subtract(alpha, wall).getbbox(), name
        print(f"{name} pigment: {alpha.getbbox()} native, {display(alpha, NEAREST).getbbox()} display")
        cels[name] = cel
    return cels


def export(frames):
    ffmpeg = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", f"{DISPLAY[0]}x{DISPLAY[1]}",
        "-framerate", str(FPS), "-i", "-", "-an",
    ]
    pixels = b"".join(frame.tobytes() for frame in frames)
    subprocess.run(ffmpeg + [
        "-f", "apng", "-plays", "0", "-final_delay", f"1/{FPS}", str(ROOT / "loop.png"),
    ], input=pixels, check=True)
    subprocess.run(ffmpeg + [
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv444p", "-movflags", "+faststart",
        str(ROOT / "preview.mp4"),
    ], input=pixels, check=True)


def verify_apng(frames):
    path = ROOT / "loop.png"
    payload = path.read_bytes()
    offset = 8
    delays = []
    while offset < len(payload):
        length, kind = struct.unpack_from(">I4s", payload, offset)
        if kind == b"acTL":
            assert struct.unpack_from(">II", payload, offset + 8) == (COUNT, 0)
        if kind == b"fcTL":
            delays.append(struct.unpack_from(">HH", payload, offset + 28))
        offset += length + 12
    assert delays == [(1, FPS)] * COUNT
    with Image.open(path) as apng:
        assert (apng.size, apng.n_frames, apng.info["loop"]) == (DISPLAY, COUNT, 0)
        for index, expected in enumerate(frames):
            apng.seek(index)
            assert apng.convert("RGB").tobytes() == expected.tobytes(), index


def main():
    p0 = load_rgb(BASE["AGED_SHEET"]).crop(BASE["CROP"])
    p0_display = display(p0)
    props = [
        polygon(BASE[name]) for name in (
            "TITLE", "DNA_AND_PLANT", "LEFT_STACK", "TUBES_AND_RACK",
            "CANDLE", "RIGHT_GLASS", "CULTURE_DISH",
        )
    ] + [polygon(MICROSCOPE)]
    fixed_props = union(props)
    props_display = [display(mask, NEAREST) for mask in props]
    matte = pose_matte(union((fixed_props, polygon(BASE["ART"]))))
    characters = character_plates(p0, matte)
    cues = cue_plates()

    @lru_cache(maxsize=None)
    def render(role, cue):
        character = characters[role]
        bubble = cues[cue]
        native = Image.alpha_composite(character.convert("RGBA"), bubble).convert("RGB")
        allowed = bubble.getchannel("A")
        if role != "original":
            allowed = union((allowed, matte))
        fixed = allowed.point(lambda v: 0 if v else 255)
        fixed_display = display(fixed, NEAREST)
        preview = Image.composite(p0_display, display(native), fixed_display)
        assert_fixed(p0, native, fixed)
        assert_fixed(p0_display, preview, fixed_display)
        for prop, shown in zip(props, props_display, strict=True):
            assert_fixed(p0, native, prop)
            assert_fixed(p0_display, preview, shown)
        if cue is None:
            artwork = polygon(BASE["ART"])
            assert_fixed(p0, native, artwork)
            assert_fixed(p0_display, preview, display(artwork, NEAREST))
        return native, preview

    timeline = []
    for (start, role, cue, _), end in zip(TRACK, [step[0] for step in TRACK[1:]] + [COUNT], strict=True):
        timeline.extend([render(role, cue)] * (end - start))
    assert timeline[0][0].tobytes() == p0.tobytes()
    assert timeline[0][1].tobytes() == p0_display.tobytes()
    assert timeline[-1][0].tobytes() == render("joy_smile", None)[0].tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    moments = [(index, label) for index, _, _, label in TRACK if label]
    for index, label in moments:
        timeline[index][0].save(native_dir / f"{index:03}-{label}.png", optimize=True)

    frames = [preview for _, preview in timeline]
    export(frames)
    verify_apng(frames)
    BASE["sheet"](ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {label}", frames[index])
        for index, label in moments
    ])
    print(f"{COUNT} decoded APNG frames verified, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
