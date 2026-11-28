"""Register the ImageGen-painted Act 9 poses and export the review loop."""

from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
STORYBOARD = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-storyboard-v1.png"
CROP = (846, 827, 1232, 1199)
SIZE = (386, 372)
DISPLAY = (534, 485)
FPS = 30
COUNT = 204
REFERENCE = (0, 0, *SIZE)

# Title lettering, wall prints, left lamp, foreground cup and right pile.
ANCHORS = ((16, 5, 124, 60), (132, 36, 306, 62), (76, 91, 116, 137),
           (135, 85, 179, 142), (4, 133, 43, 173), (5, 245, 34, 306),
           (324, 276, 378, 298), (313, 310, 377, 336))
# The seated edit family has slightly different framing. Register its whole
# plate against the props closest to the reader and the desk contact line.
DESK_ANCHORS = ((1, 249, 32, 319), (68, 333, 134, 367), (230, 335, 289, 354),
                (320, 269, 383, 316), (314, 325, 383, 354))

# Sweep of both readers, the hardcover, and the painted surprise marks.
# The shelf opening includes the full rear silhouette so it can be repainted.
ACTORS = [
    (45, 210), (47, 192), (53, 182), (53, 156), (72, 151), (90, 151),
    (116, 145), (148, 143), (183, 141), (203, 123), (204, 103),
    (211, 86), (230, 78), (251, 80), (269, 71), (302, 73),
    (320, 86), (336, 93), (350, 93), (368, 109), (372, 143),
    (382, 156), (385, 183), (385, 265), (371, 285), (307, 328),
    (248, 333), (220, 334), (167, 335), (140, 341), (110, 337),
    (84, 330), (58, 326), (42, 319), (43, 275), (46, 251),
]

# Hard holdouts. Keep the lamp housing, its pool edge at far left, and
# the pencil cup in front of any painted action. Protect the whole pile.
LAMP_CUP = [
    (0, 0), (52, 0), (52, 154), (50, 161), (40, 173), (32, 180),
    (29, 195), (29, 229), (32, 240), (36, 247), (36, 273),
    (40, 278), (41, 326), (59, 329), (61, 371), (0, 371),
]
BOOK_PILE = [
    (385, 261), (375, 264), (353, 266), (331, 269), (315, 272),
    (313, 277), (315, 289), (301, 291), (294, 294), (291, 300),
    (294, 305), (292, 322), (289, 329), (288, 371), (385, 371),
]
DESK = [
    (0, 323), (41, 321), (54, 321), (62, 324), (75, 324), (83, 327),
    (102, 329), (120, 333), (135, 337), (152, 336), (162, 334),
    (180, 331), (201, 330), (224, 328), (251, 325), (273, 322),
    (300, 320), (385, 320), (385, 371), (0, 371),
]
SEATED = [
    (43, 190), (51, 184), (81, 178), (92, 157), (120, 151),
    (148, 133), (178, 136), (198, 146), (214, 157), (235, 160),
    (243, 175), (247, 203), (257, 227), (267, 253), (273, 269),
    (285, 277), (287, 324), (247, 335), (166, 342), (73, 334),
    (42, 328),
]
FACE = [
    (83, 213), (89, 199), (102, 194), (144, 193), (175, 195),
    (189, 210), (184, 236), (168, 253), (108, 250), (88, 238),
]

TRACK = (
    (0, "original"), (24, "E_shock_peak"), (38, "E_duck_start"),
    (48, "E_duck_gone"), (58, "E_settle_in"), (66, "E_seated_proud"),
    (114, "E_seated_blink"), (121, "E_seated_proud"), (166, "E_settle_in"),
    (172, "E_duck_gone"), (178, "E_duck_start"), (184, "original"),
)
MOMENTS = {
    0: "original", 24: "E_shock_peak", 38: "E_duck_start", 48: "E_duck_gone",
    58: "E_settle_in", 66: "E_seated_proud", 114: "E_seated_blink", 203: "settle",
}


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def feather(matte, erosion, radius):
    soft = matte.filter(ImageFilter.MinFilter(erosion)).filter(ImageFilter.GaussianBlur(radius))
    return ImageChops.darker(matte, soft)


def fixed_pixels(matte):
    return matte.point(lambda value: 0 if value else 255)


def pose_mask():
    protected = ImageChops.invert(polygon(ACTORS))
    for contour in (LAMP_CUP, BOOK_PILE, DESK):
        protected = ImageChops.lighter(protected, polygon(contour))
    return feather(ImageChops.invert(protected), 3, 2), protected


def register(p0, donor, anchors=ANCHORS):
    """Fit the donor crop to static anchors with scale and translation."""
    left, top, right, bottom = REFERENCE
    width, height = right - left, bottom - top
    target = p0.convert("L").filter(ImageFilter.FIND_EDGES)
    targets = [target.crop(anchor) for anchor in anchors]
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
                for (x0, y0, x1, y1), expected in zip(anchors, targets):
                    sample = plate.crop((x0 - dx, y0 - dy, x1 - dx, y1 - dy))
                    hist = ImageChops.difference(sample, expected).histogram()
                    cost += sum(min(value, 45) * count for value, count in enumerate(hist)) / (sample.width * sample.height)
                candidates.append((cost, padding, dx, dy))
    _, scale, dx, dy = min(candidates)
    return fit(donor, scale, dx, dy), (scale, dx, dy)


def display(native, resampler=Image.Resampling.LANCZOS):
    # xMidYMin slice fills the width here. Keep the top edge fixed and
    # crop the excess height from the bottom.
    visible_height = DISPLAY[1] * SIZE[0] / DISPLAY[0]
    return native.resize(DISPLAY, resampler, box=(0, 0, SIZE[0], visible_height))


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
    scene_mask, protected = pose_mask()
    base_display = display(p0)
    protected_display = display(protected, Image.Resampling.NEAREST)
    natives = {"original": p0, "settle": p0}
    rendered = {"original": base_display, "settle": base_display}
    seated_mask = ImageChops.darker(scene_mask, feather(polygon(SEATED), 3, 3))
    face_mask = ImageChops.darker(seated_mask, feather(polygon(FACE), 3, 2))
    pose_layers = (
        ("E_shock_peak", "original", scene_mask, ANCHORS),
        ("E_duck_start", "original", scene_mask, ANCHORS),
        ("E_duck_gone", "original", scene_mask, ANCHORS),
        ("E_seated_proud", "E_duck_gone", seated_mask, DESK_ANCHORS),
        ("E_settle_in", "E_seated_proud", face_mask, DESK_ANCHORS),
        ("E_seated_blink", "E_seated_proud", face_mask, DESK_ANCHORS),
    )
    fixed = fixed_pixels(scene_mask)
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    for name, background, matte, anchors in pose_layers:
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, registration = register(p0, donor, anchors)
        print(f"{name} · scale percent delta, x, y = {registration}")
        native = Image.composite(plate, natives[background], matte)
        assert_fixed(natives[background], native, fixed_pixels(matte))
        assert_fixed(p0, native, fixed)
        assert_fixed(p0, native, protected)
        # Restore fixed pixels after resizing to stop Lanczos edge spill.
        frame = Image.composite(base_display, display(native), fixed_display)
        assert_fixed(base_display, frame, fixed_display)
        assert_fixed(base_display, frame, protected_display)
        natives[name], rendered[name] = native, frame

    frames = []
    for (start, name), (end, _) in zip(TRACK, (*TRACK[1:], (COUNT, None))):
        frames.extend([rendered[name]] * (end - start))
    assert len(frames) == COUNT
    assert natives["original"].tobytes() == p0.tobytes() == natives["settle"].tobytes()
    assert frames[0].tobytes() == base_display.tobytes() == frames[-1].tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, name in MOMENTS.items():
        natives[name].save(native_dir / f"{index:03}-{name}.png", optimize=True)

    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {name}", rendered[name])
        for index, name in MOMENTS.items()
    ])
    print(f"{COUNT} decoded frames match the render, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
