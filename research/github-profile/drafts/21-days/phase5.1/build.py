"""Register the painted Act 5 poses and export the lossless review loop."""

from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
STORYBOARD = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png"
CROP = (17, 2, 951, 843)
SIZE = (934, 841)
DISPLAY = (534, 485)
FPS = 30
COUNT = 135

# Crop supplied to ImageGen and static texture patches in native panel coordinates.
REFERENCE = (209, 157, 826, 654)
ANCHORS = ((236, 192, 359, 276), (697, 184, 813, 281),
           (745, 327, 812, 380), (307, 567, 449, 629),
           (601, 572, 727, 636))

# The outer limit of the editable hamster pixels follows the original silhouette.
# All polygons define coverage only. Both sources of visible pixels are painted.
HAMSTER = [
    (260, 497), (264, 472), (275, 444), (286, 421), (304, 402), (321, 381),
    (312, 369), (305, 350), (308, 327), (316, 309), (331, 292), (352, 281),
    (377, 282), (391, 262), (414, 245), (439, 233), (459, 224), (466, 213),
    (482, 209), (500, 215), (531, 214), (557, 217), (573, 227), (581, 247),
    (587, 263), (603, 250), (627, 245), (645, 249), (660, 263), (668, 281),
    (670, 302), (663, 320), (664, 331), (675, 343), (685, 353), (701, 370),
    (728, 380), (746, 396), (761, 419), (773, 445), (779, 474), (774, 498),
    (763, 520), (747, 537), (693, 551), (582, 587), (519, 619), (432, 583),
    (332, 558), (282, 547), (268, 529),
]

BOOK = [
    (278, 570), (280, 547), (291, 539), (305, 534), (328, 535), (371, 543),
    (412, 552), (452, 562), (482, 571), (505, 582), (522, 591), (540, 581),
    (567, 570), (597, 561), (633, 551), (666, 543), (704, 535), (734, 530),
    (752, 532), (776, 538), (786, 548), (786, 841), (254, 841), (255, 639),
    (266, 593),
]
LEFT_STACK = [(0, 285), (174, 293), (231, 345), (232, 452), (245, 461),
              (246, 572), (257, 580), (261, 634), (396, 637), (402, 841), (0, 841)]
RIGHT_STACK = [(934, 371), (887, 381), (837, 394), (839, 427), (809, 430),
               (808, 451), (779, 452), (775, 480), (775, 539), (781, 548),
               (770, 841), (934, 841)]

# First frame of each hold. A pose name selects one complete opaque painted key.
TRACK = ((0, "original"), (14, "look_up_in"), (18, "look_up"),
         (48, "look_up_in"), (52, "aha"), (66, "smile_nod"),
         (72, "original"), (78, "read_in"), (82, "read_down"),
         (116, "read_in"), (120, "original"))
MOMENTS = {0: "original", 14: "look_up_in", 18: "look_up", 52: "aha",
           66: "smile_nod", 78: "read_in", 82: "read_down", 134: "settle"}


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def pose_masks():
    silhouette = polygon(HAMSTER)
    # Preserve every original background pixel outside the traced silhouette,
    # including the title, blackboard and chalk. Protect the overlapping books
    # independently so the actor never paints over the visible page edge.
    protected = ImageChops.invert(silhouette.filter(ImageFilter.MinFilter(7)))
    for contour in (BOOK, LEFT_STACK, RIGHT_STACK):
        protected = ImageChops.lighter(protected, polygon(contour))
    inset = silhouette.filter(ImageFilter.MinFilter(9))
    soft_edge = inset.filter(ImageFilter.GaussianBlur(4))
    # Keep the small crown button anchored to the chalkboard-side silhouette.
    # The fabric and brim below it still follow the hand-drawn head pitch.
    crown = Image.new("L", (1, SIZE[1]))
    crown.putdata([max(0, min(255, round((y - 241) * 255 / 22))) for y in range(SIZE[1])])
    soft_edge = ImageChops.multiply(soft_edge, crown.resize(SIZE))
    return ImageChops.multiply(soft_edge, ImageChops.invert(protected)), protected


def register(p0, donor):
    """Fit the donor crop to static anchors with scale and translation."""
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
    for padding in (-3, -2, -1, 0, 1, 2, 3):
        plate = fit(donor_luma, padding, 0, 0).filter(ImageFilter.FIND_EDGES)
        for dx in range(-8, 9):
            for dy in range(-8, 9):
                cost = 0.08 * (abs(dx) + abs(dy) + abs(padding))
                for (x0, y0, x1, y1), expected in zip(ANCHORS, targets):
                    sample = plate.crop((x0 - dx, y0 - dy, x1 - dx, y1 - dy))
                    hist = ImageChops.difference(sample, expected).histogram()
                    cost += sum(min(value, 45) * count for value, count in enumerate(hist)) / (sample.width * sample.height)
                candidates.append((cost, padding, dx, dy))
    _, scale, dx, dy = min(candidates)
    return fit(donor, scale, dx, dy), (scale, dx, dy)


def display(native, resampler=Image.Resampling.LANCZOS):
    # xMidYMin slice scales to fill by height here. Crop the excess from
    # both horizontal edges, keeping the full native height.
    visible_width = DISPLAY[0] * SIZE[1] / DISPLAY[1]
    left = (SIZE[0] - visible_width) / 2
    return native.resize(DISPLAY, resampler, box=(left, 0, left + visible_width, SIZE[1]))


def assert_fixed(base, frame, fixed):
    difference = ImageChops.difference(base, frame)
    assert not ImageChops.multiply(difference, fixed.convert("RGB")).getbbox()


def export(frames):
    ffmpeg = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", f"{DISPLAY[0]}x{DISPLAY[1]}", "-framerate", str(FPS),
        "-i", "-", "-an",
    ]
    pixels = b"".join(frame.tobytes() for frame in frames)
    subprocess.run(ffmpeg + [
        "-f", "apng", "-plays", "0", "-final_delay", "1/30", str(ROOT / "loop.png"),
    ], input=pixels, check=True)
    # Keep the odd 485-pixel height without adding a matte row.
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
    assert delays == [(1, FPS)] * COUNT, delays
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
    p0 = load_rgb(STORYBOARD).crop(CROP)
    mask, protected = pose_masks()
    base_display = display(p0)
    protected_display = display(protected, Image.Resampling.NEAREST)
    # The upturned head exposes less of the far ear in the painted crop.
    # Keep its outside rim from P0 to avoid revealing a second ear outline.
    far_ear_rim = polygon([(646, 238), (750, 238), (750, 368), (658, 368),
                           (637, 330), (633, 309), (636, 273)])
    far_ear_fade = ImageChops.invert(far_ear_rim.filter(ImageFilter.GaussianBlur(6)))
    natives = {"original": p0, "settle": p0}
    rendered = {"original": base_display, "settle": base_display}
    for name in MOMENTS.values():
        if name in natives:
            continue
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, registration = register(p0, donor)
        print(f"{name}: scale percent delta, x, y = {registration}")
        pose_mask = ImageChops.multiply(mask, far_ear_fade) if name == "look_up" else mask
        native = Image.composite(plate, p0, pose_mask)
        fixed = pose_mask.point(lambda value: 0 if value else 255)
        fixed_display = display(fixed, Image.Resampling.NEAREST)
        assert_fixed(p0, native, fixed)
        assert_fixed(p0, native, protected)
        frame = Image.composite(base_display, display(native), fixed_display)
        assert_fixed(base_display, frame, fixed_display)
        assert_fixed(base_display, frame, protected_display)
        natives[name], rendered[name] = native, frame

    frames = [rendered[next(name for start, name in reversed(TRACK) if start <= index)]
              for index in range(COUNT)]
    assert natives["original"].tobytes() == p0.tobytes() == natives["settle"].tobytes()
    assert frames[0].tobytes() == base_display.tobytes() == frames[-1].tobytes()
    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, name in MOMENTS.items():
        natives[name].save(native_dir / f"{index:03}-{name}.png", optimize=True)
    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", [(f"{index:03} | {index / FPS:.2f} s | {name}", rendered[name])
                                    for index, name in MOMENTS.items()])
    print("135 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
