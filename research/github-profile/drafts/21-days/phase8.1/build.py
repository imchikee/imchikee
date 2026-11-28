"""Assemble the painted Act 8 poses and portal phases on the original plate."""

from functools import lru_cache
from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
STORYBOARD = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-storyboard-v1.png"
CROP = (435, 827, 817, 1199)
SIZE = (382, 372)
DISPLAY = (534, 485)
FPS = 30
COUNT = 150

# Fixed title strokes, door fittings, and books supply registration landmarks.
ANCHORS = ((12, 8, 308, 54), (187, 55, 219, 106), (258, 68, 332, 100),
           (8, 248, 59, 280), (35, 303, 57, 329), (286, 271, 366, 306))

# Native contours. ImageDraw supplies coverage only. Original artwork and the
# ImageGen donors supply every scene pixel, including all light and texture.
APERTURE = [(226, 177), (232, 155), (239, 140), (247, 127), (258, 118),
            (270, 112), (284, 108), (298, 108), (308, 110), (318, 120),
            (327, 137), (332, 154), (338, 172), (341, 195), (341, 222),
            (339, 240), (328, 245), (324, 259), (285, 259), (262, 253),
            (241, 233), (225, 207)]
TUBES = [
    [(68, 105), (72, 98), (78, 98), (84, 104), (84, 137), (82, 148), (71, 148), (70, 136)],
    [(27, 195), (32, 189), (55, 176), (64, 176), (61, 184), (39, 202), (33, 205), (27, 203)],
    [(87, 174), (93, 173), (119, 188), (126, 195), (125, 201), (119, 204), (112, 199), (90, 184)],
]
CONSOLE = [(242, 372), (244, 362), (248, 358), (253, 332), (262, 300),
           (270, 278), (279, 260), (286, 259), (324, 259), (328, 246),
           (332, 241), (350, 240), (354, 242), (357, 236), (382, 236), (382, 372)]
PROPS = [(0, 211), (12, 212), (16, 239), (52, 244), (57, 252), (63, 261),
         (64, 270), (74, 269), (75, 263), (76, 259), (87, 259), (92, 263),
         (91, 271), (93, 292), (92, 320), (91, 327), (111, 327),
         (115, 334), (121, 347), (119, 353), (111, 355), (76, 348),
         (79, 357), (63, 367), (13, 372), (0, 372)]
# Union of the original and donor footprints, including the space swept by the
# lever. Separate front protection keeps the console and its raised controls.
ACTOR = [(91, 283), (98, 263), (117, 252), (125, 243), (133, 233), (124, 224),
         (125, 210), (131, 200), (147, 197), (153, 187), (165, 178), (181, 175),
         (199, 174), (209, 181), (214, 179), (219, 174), (231, 174), (243, 179),
         (252, 191), (250, 201), (261, 211), (268, 226), (274, 232), (282, 232),
         (284, 222), (295, 221), (302, 222), (310, 224), (321, 224), (326, 235),
         (324, 251), (313, 260), (279, 271), (275, 304), (267, 346), (242, 359),
         (228, 366), (118, 366), (105, 357), (106, 334), (108, 322), (98, 318),
         (91, 311)]
# Exposed metal immediately above the original cap and ears.
ARCH = [(165, 170), (180, 160), (231, 155), (237, 164), (231, 175), (224, 175),
        (217, 177), (211, 184), (205, 180), (201, 177), (194, 176), (184, 177),
        (174, 179), (168, 181), (165, 184)]

ACTOR_TRACK = ((0, None), (14, "H_pull_mid"), (18, "H_pull_down"),
               (48, "H_step_mid"), (54, "H_step_ready"), (110, "H_step_mid"),
               (116, "H_pull_down"), (122, "H_pull_mid"), (127, None))
PORTAL_PHASES = (None, "V_swirl_1", "V_swirl_2")
MOMENTS = {0: "original", 14: "H_pull_mid", 18: "H_pull_down",
           48: "H_step_mid", 54: "H_step_ready", 149: "settle"}


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def register(p0, donor):
    """Fit the whole donor crop to fixed texture anchors by scale and translation."""
    box, anchors = (0, 0, *SIZE), ANCHORS
    left, top, right, bottom = box
    width, height = right - left, bottom - top
    target = p0.convert("L").filter(ImageFilter.FIND_EDGES)
    targets = [target.crop(anchor) for anchor in anchors]
    donor_luma = donor.convert("L")

    def anchor_error(plate, dx, dy):
        error = 0
        for anchor, expected in zip(anchors, targets):
            x0, y0, x1, y1 = anchor
            sample = plate.crop((x0 - dx, y0 - dy, x1 - dx, y1 - dy))
            hist = ImageChops.difference(sample, expected).histogram()
            error += sum(min(value, 45) * count for value, count in enumerate(hist)) / sample.width / sample.height
        return error

    def fit(source, padding, dx, dy):
        scale = 1 + padding / 100
        # Align the center of the crop, then use the anchor-derived offset.
        canvas = Image.new(source.mode, SIZE)
        crop = source.resize((round(width * scale), round(height * scale)), Image.Resampling.LANCZOS)
        canvas.paste(crop, (round(left + (width - crop.width) / 2) + dx,
                            round(top + (height - crop.height) / 2) + dy))
        return canvas

    candidates = []
    for padding in range(-3, 4):
        plate = fit(donor_luma, padding, 0, 0).filter(ImageFilter.FIND_EDGES)
        for dx in range(-8, 9):
            for dy in range(-8, 9):
                cost = anchor_error(plate, dx, dy) + 0.12 * (abs(dx) + abs(dy) + abs(padding))
                candidates.append((cost, padding, dx, dy))
    _, scale, dx, dy = min(candidates)
    registration = (scale, dx, dy)
    return fit(donor, *registration), registration


def display(native, resampler=Image.Resampling.LANCZOS):
    visible_height = DISPLAY[1] * SIZE[0] / DISPLAY[0]
    return native.resize(DISPLAY, resampler, box=(0, 0, SIZE[0], visible_height))


def export(frames):
    ffmpeg = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", "534x485", "-framerate", str(FPS),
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


def union(mattes):
    result = Image.new("L", SIZE)
    for matte in mattes:
        result = ImageChops.lighter(result, matte)
    return result


def inset_feather(matte, inset, radius):
    interior = matte.filter(ImageFilter.MinFilter(inset))
    return ImageChops.multiply(matte, interior.filter(ImageFilter.GaussianBlur(radius)))


def masks():
    foreground = union(map(polygon, (PROPS, CONSOLE, ARCH)))
    actor = ImageChops.subtract(polygon(ACTOR), foreground)
    # The portal donors contain P0's visible lever and character. Cut those
    # out of the effect layer before placing the independently timed poses.
    original_occlusion = polygon([
        (218, 170), (239, 170), (248, 185), (246, 201), (258, 215),
        (269, 234), (280, 241), (283, 225), (289, 221), (302, 221),
        (310, 229), (309, 241), (300, 249), (290, 261), (235, 270), (218, 225),
    ])
    portal = ImageChops.subtract(polygon(APERTURE), original_occlusion)
    effect = union([inset_feather(portal, 5, 2.6),
                    *(inset_feather(polygon(tube), 3, 1.5) for tube in TUBES)])
    actor = ImageChops.subtract(inset_feather(actor, 3, 1.4), foreground)
    effect = ImageChops.subtract(effect, foreground)
    protected = ImageChops.invert(union((actor, effect)).point(lambda value: 255 if value else 0))
    return actor, effect, protected


def verify_fixed(p0, frame, fixed):
    assert not ImageChops.multiply(ImageChops.difference(p0, frame), fixed.convert("RGB")).getbbox()


def portal_phase(index):
    if 14 <= index < 22:
        turn = (index - 14) // 6
    elif 22 <= index < 110:
        turn = 1 + (index - 22) // 4
    elif 110 <= index < 127:
        turn = 23 + (index - 110) // 6
    else:
        return None
    return PORTAL_PHASES[turn % len(PORTAL_PHASES)]


def main():
    p0 = load_rgb(STORYBOARD).crop(CROP)
    actor, effect, protected = masks()
    render_base = display(p0)
    display_protected = display(protected, Image.Resampling.NEAREST)
    paintings = {}
    names = [name for _, name in ACTOR_TRACK if name] + list(PORTAL_PHASES[1:])
    for name in dict.fromkeys(names):
        paintings[name], fit = register(p0, load_rgb(ROOT / "source" / f"{name}.png"))
        print(f"{name}: scale delta (%), dx, dy = {fit}")

    @lru_cache(maxsize=None)
    def compose(pose, phase):
        native = p0.copy()
        active = Image.new("L", SIZE)
        for name, mask in ((phase, effect), (pose, actor)):
            if name is not None:
                native.paste(paintings[name], (0, 0), mask)
                active = ImageChops.lighter(active, mask)
        support = active.point(lambda value: 255 if value else 0)
        fixed = ImageChops.invert(support)
        verify_fixed(p0, native, fixed)
        verify_fixed(p0, native, protected)
        display_fixed = display(fixed, Image.Resampling.NEAREST)
        # Disallow Lanczos spill onto neighboring pixels of the original art.
        rendered = Image.composite(render_base, display(native), display_fixed)
        verify_fixed(render_base, rendered, display_fixed)
        verify_fixed(render_base, rendered, display_protected)
        return native, rendered

    natives = []
    frames = []
    for index in range(COUNT):
        pose = next(name for start, name in reversed(ACTOR_TRACK) if start <= index)
        native, frame = compose(pose, portal_phase(index))
        natives.append(native)
        frames.append(frame)
    assert natives[0].tobytes() == p0.tobytes() == natives[-1].tobytes()
    assert frames[0].tobytes() == render_base.tobytes() == frames[-1].tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    panels = []
    for index, name in MOMENTS.items():
        natives[index].save(native_dir / f"{index:03}-{name}.png", optimize=True)
        panels.append((f"{index:03} | {index / FPS:.2f} s | {name}", frames[index]))
    for name in PORTAL_PHASES[1:]:
        native, frame = compose(None, name)
        native.save(native_dir / f"{name}.png", optimize=True)
        panels.append((f"Portal only | {name}", frame))
    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", panels, columns=2)
    print("150 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
