"""Register the complete Act 6 painted poses directly (no warp/morph) and export the review loop."""

from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
AGED_SHEET = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png"
CROP = (965, 3, 1858, 842)
SIZE = (893, 839)
DISPLAY = (534, 485)
FPS = 30
COUNT = 135

REFERENCE = (0, 0, *SIZE)
ANCHORS = (
    (43, 23, 650, 144),  # painted title
    (26, 221, 244, 464),  # left book labels and edges
    (554, 129, 653, 250),  # hanging art
    (718, 64, 831, 380),  # DNA poster
    (600, 503, 733, 708),  # microscope body and platform
    (173, 701, 426, 803),  # rack and colored tubes
    (778, 560, 886, 737),  # violet flask
)

# Complete hamster silhouette in P0 (cap crown, both ears, cheeks, torso, paw).
HAMSTER_FULL = [
    (254, 412), (274, 385), (300, 360), (297, 336), (305, 310), (324, 294),
    (356, 286), (367, 266), (388, 248), (416, 234), (446, 223), (470, 222),
    (492, 226), (522, 228), (546, 244), (562, 274), (576, 270), (598, 262),
    (624, 265), (646, 280), (656, 306), (654, 332), (664, 354), (696, 378),
    (722, 408), (738, 446), (742, 488), (732, 526), (708, 558), (662, 588),
    (602, 622), (550, 646), (485, 650), (390, 646), (290, 636), (262, 540),
]

TITLE = [(0, 0), (689, 0), (688, 112), (521, 112), (517, 174), (0, 174)]
ART = [(555, 112), (657, 108), (657, 248), (555, 248)]
DNA_AND_PLANT = [(669, 0), (893, 0), (893, 546), (782, 546),
                 (767, 504), (775, 448), (748, 435), (751, 409),
                 (732, 409), (702, 381), (674, 356), (669, 340)]
MICROSCOPE = [
    (514, 675), (551, 669), (556, 650), (562, 622), (566, 600),
    (568, 586), (568, 569), (566, 555), (562, 541), (566, 527),
    (573, 516), (583, 507), (587, 499),
    (583, 491), (584, 484), (590, 476), (580, 457), (571, 454),
    (565, 447), (565, 434), (570, 426), (578, 419), (588, 417),
    (598, 419), (606, 424), (611, 433), (613, 442), (622, 452),
    (628, 464), (640, 464), (648, 471), (714, 548), (714, 573),
    (703, 592), (734, 595), (741, 624), (720, 650), (777, 671),
    (778, 717), (709, 734), (512, 727),
]
LEFT_STACK = [(0, 210), (253, 215), (254, 392), (271, 390),
              (273, 470), (283, 468), (285, 532), (295, 536),
              (296, 606), (295, 659), (298, 680), (282, 748), (0, 762)]
TUBES_AND_RACK = [(164, 704), (204, 696), (205, 665), (269, 663),
                  (275, 706), (285, 704), (289, 652), (349, 652),
                  (349, 704), (363, 704), (361, 626), (428, 625),
                  (428, 702), (476, 708), (476, 839), (164, 839)]
CANDLE = [(454, 629), (465, 629), (474, 650), (468, 658), (469, 678),
          (508, 683), (513, 756), (433, 763), (433, 684), (452, 678),
          (452, 658), (444, 651)]
RIGHT_GLASS = [(750, 496), (779, 495), (786, 511), (781, 545),
               (794, 552), (797, 570), (800, 529), (893, 526),
               (893, 781), (760, 782), (717, 724), (714, 622),
               (716, 571), (732, 553), (734, 508)]
CULTURE_DISH = [(570, 745), (635, 723), (756, 724), (807, 746),
                (812, 807), (765, 838), (566, 838), (550, 805)]

# Each timing change selects one registered whole-character drawing.
TRACK = (
    (0, "original"), (10, "focus_1"), (13, "focus_2"), (22, "focus_3"),
    (31, "focus_2"), (37, "focus_1"), (40, "original"),
    (44, "back_1"), (47, "back_2"), (50, "back_3"), (53, "discover"),
    (68, "happy_nod_in"), (71, "happy_nod"), (80, "happy_nod_in"),
    (83, "admire_in"), (87, "admire"), (107, "happy_nod"),
    (116, "admire_in"), (119, "admire"),
)


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def pose_masks():
    # Cover the union of P0 and every moved full-body pose (lean in + pull back)
    # with an outward margin in the clean wall area so cap, ears, cheeks, and paw
    # stay 100% opaque with zero ghosting and zero cap distortion.
    union = Image.new("L", SIZE)
    for dx, dy in ((0, 0), (10, 12), (-26, -28)):
        shifted = [(x + dx, y + dy) for x, y in HAMSTER_FULL]
        union = ImageChops.lighter(union, polygon(shifted))
    expanded = union.filter(ImageFilter.MaxFilter(15))
    soft_edge = expanded.filter(ImageFilter.GaussianBlur(2.5))
    protected = ImageChops.invert(expanded.filter(ImageFilter.MaxFilter(13)))
    for contour in (TITLE, ART, DNA_AND_PLANT, MICROSCOPE, LEFT_STACK,
                    TUBES_AND_RACK, CANDLE, RIGHT_GLASS, CULTURE_DISH):
        protected = ImageChops.lighter(protected, polygon(contour))
    return ImageChops.multiply(soft_edge, ImageChops.invert(protected)), protected


def register(p0, donor):
    """Fit the complete donor to static wall, book, and microscope anchors."""
    left, top, right, bottom = REFERENCE
    width, height = right - left, bottom - top
    target = p0.convert("L").filter(ImageFilter.FIND_EDGES)
    targets = [target.crop(anchor) for anchor in ANCHORS]
    donor_luma = donor.convert("L")

    def fit(source, padding, dx, dy):
        scale = 1 + padding / 100
        crop = source.resize((round(width * scale), round(height * scale)),
                             Image.Resampling.LANCZOS)
        canvas = Image.new(source.mode, SIZE)
        canvas.paste(crop, (round(left + (width - crop.width) / 2) + dx,
                            round(top + (height - crop.height) / 2) + dy))
        return canvas

    candidates = []
    for padding in (-2, -1, 0, 1, 2):
        plate = fit(donor_luma, padding, 0, 0).filter(ImageFilter.FIND_EDGES)
        for dx in range(-6, 7):
            for dy in range(-6, 7):
                cost = 0.08 * (abs(dx) + abs(dy) + abs(padding))
                for (x0, y0, x1, y1), expected in zip(ANCHORS, targets):
                    sample = plate.crop((x0 - dx, y0 - dy, x1 - dx, y1 - dy))
                    hist = ImageChops.difference(sample, expected).histogram()
                    cost += sum(min(v, 45) * c for v, c in enumerate(hist)) / (sample.width * sample.height)
                candidates.append((cost, padding, dx, dy))
    _, scale, dx, dy = min(candidates)
    return fit(donor, scale, dx, dy), (scale, dx, dy)


def display(native, resampler=Image.Resampling.LANCZOS):
    visible_height = DISPLAY[1] * SIZE[0] / DISPLAY[0]
    return native.resize(DISPLAY, resampler, box=(0, 0, SIZE[0], visible_height))


def assert_fixed(base, frame, fixed):
    difference = ImageChops.difference(base, frame)
    assert not ImageChops.multiply(difference, fixed.convert("RGB")).getbbox()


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


def sheet(output, frames, columns=3):
    width, height = frames[0][1].size
    gap, heading = 8, 28
    rows = (len(frames) + columns - 1) // columns
    grid = Image.new("RGB", (columns * (width + gap) + gap,
                            rows * (height + heading + gap) + gap), "#f1e7d7")
    label = ImageDraw.Draw(grid)
    font = ImageFont.load_default(size=16)
    for slot, (title, frame) in enumerate(frames):
        x = gap + slot % columns * (width + gap)
        y = gap + slot // columns * (height + heading + gap)
        label.text((x + 4, y + 4), title, fill="#442b20", font=font)
        grid.paste(frame, (x, y + heading))
    grid.save(output, quality=95, subsampling=0)


def main():
    p0 = load_rgb(AGED_SHEET).crop(CROP)
    mask, protected = pose_masks()
    fixed = mask.point(lambda value: 0 if value else 255)
    base_display = display(p0)
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    protected_display = display(protected, Image.Resampling.NEAREST)

    natives = {"original": p0}
    rendered = {"original": base_display}
    for _, name in TRACK:
        if name in natives:
            continue
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, reg = register(p0, donor)
        print(f"{name:22s}: scale percent delta, x, y = {reg}")
        native = Image.composite(plate, p0, mask)
        assert_fixed(p0, native, fixed)
        assert_fixed(p0, native, protected)
        frame = Image.composite(base_display, display(native), fixed_display)
        assert_fixed(base_display, frame, fixed_display)
        assert_fixed(base_display, frame, protected_display)
        natives[name], rendered[name] = native, frame

    frames = [rendered[next(name for start, name in reversed(TRACK) if start <= index)]
              for index in range(COUNT)]
    assert frames[0].tobytes() == base_display.tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    moments = {}
    for start, name in TRACK:
        moments.setdefault(name, start)
    for label, index in (*moments.items(), ("end-admire", COUNT - 1)):
        pose_name = next(name for start, name in reversed(TRACK) if start <= index)
        natives[pose_name].save(native_dir / f"{index:03}-{label}.png", optimize=True)

    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {label}", frames[index])
        for label, index in (*moments.items(), ("end-admire", COUNT - 1))
    ])
    print("135 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
