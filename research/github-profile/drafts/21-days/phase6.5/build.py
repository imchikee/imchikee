"""Register and composite the three hand-painted Act 6 tracks."""

from functools import lru_cache
from pathlib import Path
from runpy import run_path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
BASELINE = run_path(str(ROOT.parent / "phase6.4" / "build.py"))
SIZE, DISPLAY, COUNT, FPS = (BASELINE[key] for key in ("SIZE", "DISPLAY", "COUNT", "FPS"))
load_rgb = BASELINE["load_rgb"]
polygon = BASELINE["polygon"]
display = BASELINE["display"]
assert_fixed = BASELINE["assert_fixed"]

CHARACTER_BOX = (218, 178, 787, 695)
CANDLE_BOX = (438, 605, 498, 680)
LAB_BOX = (193, 612, 893, 844)

CHARACTER = (
    (0, "original"), (12, "focus_1"), (16, "focus_2"), (31, "focus_1"),
    (36, "focus_2"), (48, "focus_1"), (53, "original"), (62, "smile_in"),
    (67, "smile_calm"), (87, "smile_breathe"), (109, "smile_calm"),
)
CANDLE = ("original", "candle_a", "original", "candle_b")
LAB = ("original", "lab_1", "lab_2")
MOMENTS = (
    (0, "original"), (12, "focus_1"), (16, "focus_2"), (15, "candle_a"),
    (25, "lab_1"), (29, "candle_b"), (37, "lab_2"), (53, "focus-pause"),
    (62, "smile_in"), (67, "smile_calm"), (87, "smile_breathe"), (134, "end-smile"),
)

# The full cap and both ears travel together. The lower boundary feathers
# across the forehead and cheeks, with the ink rims below the feather.
CROWN = (
    (280, 410), (282, 331), (315, 293), (348, 289), (353, 262),
    (400, 232), (441, 216), (492, 217), (543, 225), (566, 257),
    (623, 255), (655, 275), (665, 315), (659, 344), (682, 381),
    (652, 384), (619, 366), (572, 361), (525, 383), (468, 384),
    (424, 389), (375, 405), (318, 419), (283, 430),
)
CAP_INK = (
    (352, 288), (378, 260), (414, 241), (436, 233), (439, 225),
    (466, 221), (475, 226), (519, 229), (541, 240), (559, 271),
    (565, 286), (583, 291), (600, 300), (605, 311), (599, 321),
    (571, 318), (547, 321), (512, 334), (466, 340), (436, 331),
    (414, 323), (397, 312), (372, 300),
)
# The fixed eye-side ring and black ocular are intentionally one holdout.
OCULAR = (
    (555, 439), (561, 425), (571, 414), (585, 410), (598, 408),
    (612, 414), (624, 426), (628, 444), (627, 449), (648, 451),
    (693, 500), (717, 541), (707, 553), (649, 498), (621, 477),
    (587, 491), (569, 520), (557, 548), (552, 542), (558, 524), (572, 497),
    (574, 482), (565, 455),
)

# Fade back into P0 before the fixed cheek outline and the wall behind it.
CHEEK_EDGE = (
    (643, 342), (649, 359), (659, 375), (681, 393), (699, 406),
    (711, 424), (722, 444), (727, 466), (727, 489), (721, 510),
    (707, 530), (690, 548), (720, 595), (893, 595), (893, 342),
)

# These contours describe interior pigment only. No lip, rack or glass outline
# belongs to the lab track. The rack's crossbar separates each tube's windows.
LIQUIDS = (
    ((227, 753), (250, 753), (250, 798), (247, 805), (236, 807), (230, 802)),
    ((302, 702), (324, 702), (325, 706), (302, 706)),
    ((301, 736), (327, 736), (327, 799), (320, 808), (310, 808), (303, 802)),
    ((377, 690), (404, 690), (404, 707), (377, 707)),
    ((378, 736), (405, 736), (404, 799), (397, 807), (387, 807), (381, 802)),
    ((591, 774), (607, 766), (630, 760), (656, 756), (706, 756),
     (739, 762), (763, 769), (773, 776), (754, 779), (724, 784),
     (674, 786), (625, 784), (605, 782)),
    ((578, 798), (601, 804), (630, 807), (669, 810), (724, 809),
     (757, 804), (781, 798), (780, 804), (762, 813), (731, 819),
     (679, 822), (627, 820), (597, 813), (579, 805)),
    ((821, 664), (865, 661), (873, 672), (884, 708), (892, 735),
     (882, 745), (860, 750), (823, 749), (800, 745), (794, 738),
     (806, 713), (811, 687)),
)
FLASK_REFLECTIONS = (
    ((809, 666), (820, 666), (818, 682), (811, 704), (803, 726),
     (790, 734), (786, 727), (798, 692)),
    ((864, 665), (870, 669), (886, 708), (891, 730), (885, 741),
     (876, 736), (876, 724), (870, 701), (862, 680)),
)
FLAME = (
    (449, 629), (464, 628), (471, 637), (475, 650), (469, 658),
    (454, 658), (446, 652), (446, 641),
)
ALIGN = {
    "focus_1": (214, 175, 789, 692),
    "smile_breathe": (218, 170, 787, 687),
}


def union(contours):
    mask = Image.new("L", SIZE)
    for contour in contours:
        mask = ImageChops.lighter(mask, polygon(contour))
    return mask


def interior(mask, radius):
    """Feather inward so the protected edge retains the baseline RGB."""
    return ImageChops.multiply(mask, mask.filter(ImageFilter.GaussianBlur(radius)))


def masks():
    hard_props = union(BASELINE[key] for key in (
        "TITLE", "ART", "DNA_AND_PLANT", "MICROSCOPE", "LEFT_STACK",
        "TUBES_AND_RACK", "CANDLE", "RIGHT_GLASS", "CULTURE_DISH",
    ))
    hard_props = ImageChops.lighter(hard_props, polygon(OCULAR))
    silhouette = polygon(BASELINE["HAMSTER_FULL"]).filter(ImageFilter.MaxFilter(21))
    outer = silhouette.filter(ImageFilter.GaussianBlur(2.5))
    cheek = polygon(CHEEK_EDGE).filter(ImageFilter.GaussianBlur(3))
    books = polygon(BASELINE["LEFT_STACK"]).filter(ImageFilter.MaxFilter(15))
    books = books.filter(ImageFilter.GaussianBlur(3))
    holdout = ImageChops.lighter(hard_props, ImageChops.lighter(cheek, books))
    matte = ImageChops.multiply(outer, ImageChops.invert(holdout))
    liquid = ImageChops.subtract(union(LIQUIDS), union(FLASK_REFLECTIONS))
    return matte, interior(polygon(FLAME), 2), interior(liquid, 1.5)


def place(name, box):
    """Register a complete donor crop by one resize and a canvas translation."""
    image = load_rgb(ROOT / "source" / f"{name}.png")
    left, top, right, bottom = box
    plate = Image.new("RGB", SIZE)
    scaled = image.resize((right - left, bottom - top), Image.Resampling.LANCZOS)
    plate.paste(scaled, (left, top))
    return plate


def character_plates(p0, mask):
    plates = {"original": p0}
    crown = polygon(CROWN).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(3))
    cap = polygon(CAP_INK)
    for name in dict.fromkeys(name for _, name in CHARACTER if name != "original"):
        drawn = place(name, ALIGN.get(name, CHARACTER_BOX))
        shift = {"focus_1": (1, 1), "smile_breathe": (0, 2)}.get(name, (0, 0))
        cap_and_ears = ImageChops.offset(p0, *shift)
        complete = Image.composite(cap_and_ears, drawn, crown)
        plates[name] = Image.composite(complete, p0, mask)
        assert_fixed(cap_and_ears, plates[name], ImageChops.offset(cap, *shift))
    return plates


def state(index):
    character = next(name for start, name in reversed(CHARACTER) if index >= start)
    candle = CANDLE[((index - 6) * 2 // 13) % len(CANDLE)] if index >= 6 else "original"
    if index < 8:
        lab = "original"
    elif index < 66:
        lab = LAB[((index - 8) // 10) % len(LAB)]
    else:
        # Continue the phase sequence across the point where the pace changes.
        lab = LAB[(6 + (index - 66) // 7) % len(LAB)]
    return character, candle, lab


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
    payload = (ROOT / "loop.png").read_bytes()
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
    with Image.open(ROOT / "loop.png") as apng:
        assert apng.size == DISPLAY and apng.n_frames == COUNT and apng.info["loop"] == 0
        for index, expected in enumerate(frames):
            apng.seek(index)
            assert apng.convert("RGB").tobytes() == expected.tobytes(), index


def main():
    p0 = load_rgb(BASELINE["AGED_SHEET"]).crop(BASELINE["CROP"])
    character_mask, candle_mask, lab_mask = masks()
    characters = character_plates(p0, character_mask)
    candles = {name: place(name, CANDLE_BOX) for name in ("candle_a", "candle_b")}
    labs = {name: place(name, LAB_BOX) for name in LAB[1:]}
    allowed = ImageChops.lighter(character_mask, ImageChops.lighter(candle_mask, lab_mask))
    fixed = allowed.point(lambda value: 0 if value else 255)
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    p0_display = display(p0)

    @lru_cache(maxsize=None)
    def render(character, candle, lab):
        native = characters[character]
        if candle in candles:
            native = Image.composite(candles[candle], native, candle_mask)
        if lab in labs:
            native = Image.composite(labs[lab], native, lab_mask)
        assert_fixed(p0, native, fixed)
        preview = Image.composite(p0_display, display(native), fixed_display)
        assert_fixed(p0_display, preview, fixed_display)
        return native, preview

    timeline = [render(*state(index)) for index in range(COUNT)]
    assert timeline[0][0].tobytes() == p0.tobytes()
    assert timeline[0][1].tobytes() == p0_display.tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, label in MOMENTS:
        timeline[index][0].save(native_dir / f"{index:03}-{label}.png", optimize=True)

    frames = [preview for _, preview in timeline]
    export(frames)
    verify_apng(frames)
    BASELINE["sheet"](ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {label}", frames[index])
        for index, label in MOMENTS
    ])
    print(f"{COUNT} decoded APNG frames match the render, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
