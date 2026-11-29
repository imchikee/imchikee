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

# The matte follows the union of the painted hamster contours.
# All polygons define coverage only. Both sources of visible pixels are painted.
HAMSTER = [
    (254, 497), (259, 472), (269, 444), (281, 421), (300, 402), (316, 381),
    (307, 369), (300, 350), (303, 327), (311, 306), (327, 288), (350, 276),
    (374, 277), (387, 258), (411, 241), (437, 229), (456, 220), (463, 209),
    (482, 204), (500, 210), (531, 209), (559, 212), (577, 224), (586, 245),
    (590, 254), (605, 243), (628, 240), (649, 245), (666, 260), (675, 280),
    (677, 302), (672, 320), (670, 331), (680, 343), (691, 354), (704, 369),
    (732, 376), (750, 392), (765, 416), (777, 444), (781, 474), (774, 498),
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
# The chalk strokes nearest the added board clearance are hard holdouts.
CHALK_AXIS = [(641, 215), (738, 207), (742, 247), (711, 248), (710, 310),
              (686, 310), (686, 246), (659, 246), (658, 250), (644, 247)]
WORMHOLE = [(689, 334), (704, 319), (726, 306), (743, 292), (760, 268),
            (601, 193), (592, 160), (934, 86), (934, 381), (747, 377),
            (721, 372), (704, 364), (693, 354), (688, 346)]
CHALK_ABOVE_CAP = [(520, 185), (581, 180), (582, 212), (567, 215),
                   (560, 204), (520, 203)]

# First frame of each hold. A pose name selects one complete opaque painted key.
TRACK = ((0, "original"), (10, "look_up_in"), (13, "look_up"),
         (26, "look_up_breathe"), (38, "look_up"), (45, "look_up_in"),
         (47, "aha_in"), (49, "aha"), (61, "nod_in"), (63, "smile_nod"),
         (70, "nod_to_read"), (73, "read_in"), (76, "read_down"),
         (91, "read_down_shift"), (105, "read_down"), (113, "read_in"),
         (116, "settle_in"), (119, "original"))
FIRST_FRAME = {name: start for start, name in reversed(TRACK)}
MOMENTS = dict(sorted((start, name) for name, start in FIRST_FRAME.items()))
MOMENTS[COUNT - 1] = "settle"


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def pose_masks():
    silhouette = polygon(HAMSTER)
    # Expand the active matte slightly into the plain chalkboard margin around
    # the cap, ears, and cheeks so every moved head pose stays 100% opaque with
    # zero ghosting of P0's original silhouette, while keeping chalk, wormhole,
    # title, and overlapping books strictly locked to P0.
    expanded = silhouette.filter(ImageFilter.MaxFilter(17))
    soft_edge = expanded.filter(ImageFilter.GaussianBlur(2.5))
    outer_fixed = ImageChops.invert(expanded.filter(ImageFilter.MaxFilter(15)))
    protected = outer_fixed
    for contour in (BOOK, LEFT_STACK, RIGHT_STACK, CHALK_AXIS, WORMHOLE, CHALK_ABOVE_CAP):
        protected = ImageChops.lighter(protected, polygon(contour))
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


def align_page_scan(plate):
    """Reduce the scan to 2–3 px without translating the surrounding chalk."""
    xs = (360, 410, 651, 718)
    ys = (342, 393, 577, 606)
    mesh = []
    for left, right in zip(xs, xs[1:]):
        for top, bottom in zip(ys, ys[1:]):
            corners = ((left, top), (left, bottom), (right, bottom), (right, top))
            source = []
            for x, y in corners:
                # Shift the entire painted face and paw as one surface.
                if x in xs[1:-1] and y in ys[1:-1]:
                    x, y = x + 3, y - 2
                source.extend((x, y))
            mesh.append(((left, top, right, bottom), source))
    aligned = plate.transform(SIZE, Image.Transform.MESH, mesh, Image.Resampling.BICUBIC)
    region = (xs[0], ys[0], xs[-1], ys[-1])
    plate.paste(aligned.crop(region), region)
    return plate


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
    fixed = mask.point(lambda value: 0 if value else 255)
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    natives = {"original": p0, "settle": p0}
    rendered = {"original": base_display, "settle": base_display}
    for name in MOMENTS.values():
        if name in natives:
            continue
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, registration = register(p0, donor)
        print(f"{name}: scale percent delta, x, y = {registration}")
        if name == "read_down_shift":
            plate = align_page_scan(plate)
        native = Image.composite(plate, p0, mask)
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
