"""Register the painted Act 7 poses and export the lossless review loop."""

from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageMath, ImageStat

ROOT = Path(__file__).resolve().parent
STORYBOARD = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-storyboard-v1.png"
CROP = (20, 827, 406, 1199)
SIZE = (386, 372)
DISPLAY = (534, 485)
FPS = 30
COUNT = 138
REFERENCE = (0, 0, *SIZE)

# Title, shelf, book spines, cap on the foreground bottle, and notebook.
ANCHORS = ((12, 5, 212, 63), (320, 14, 376, 74), (10, 229, 68, 247),
           (8, 312, 103, 326), (352, 241, 379, 253), (147, 357, 232, 365))

# Union of the original silhouette and the painted motion envelope. The
# shoulder and flask share a single matte so their contact is painted together.
HAMSTER = [
    (67, 159), (82, 140), (91, 132), (92, 117), (105, 96), (123, 81),
    (137, 77), (151, 76), (167, 77), (185, 78), (210, 80),
    (231, 74), (252, 76), (277, 88), (294, 104), (299, 120),
    (313, 122), (325, 136), (332, 154), (328, 169), (317, 185),
    (325, 206), (324, 225), (313, 247), (320, 251), (322, 267),
    (312, 282), (292, 296), (292, 311), (287, 337), (284, 356),
    (139, 358), (111, 337), (86, 312), (79, 282), (79, 261),
    (75, 244), (83, 234), (72, 219), (67, 200), (66, 180),
]
# The first three zones contain the floating gray tufts. The last two
# accommodate nearby gold glints in the approved pose plates.
MAGIC = [
    [(14, 154), (30, 146), (54, 149), (68, 156), (71, 181),
     (66, 201), (53, 207), (30, 195), (17, 180)],
    [(338, 206), (350, 195), (359, 182), (369, 172), (385, 172),
     (385, 213), (374, 221), (352, 225), (338, 222)],
    [(313, 230), (323, 224), (341, 225), (346, 235), (342, 246),
     (326, 251), (313, 251)],
    [(74, 126), (80, 127), (83, 140), (74, 151), (66, 149), (65, 137)],
    [(329, 166), (339, 168), (347, 178), (345, 187),
     (339, 196), (331, 197), (325, 182)],
]
BOOKS = [
    (0, 202), (11, 204), (36, 206), (37, 210), (33, 218),
    (69, 219), (75, 225), (76, 246), (85, 249), (87, 273),
    (97, 275), (101, 301), (112, 301), (116, 304), (117, 333),
    (129, 336), (139, 339), (141, 350), (141, 371), (0, 371),
]
GLASS = [
    (279, 351), (278, 338), (281, 327), (289, 323), (295, 314),
    (294, 298), (298, 295), (322, 295), (325, 299), (324, 313),
    (329, 317), (329, 322), (333, 319), (334, 311), (336, 305),
    (341, 299), (346, 299), (351, 293), (354, 288), (355, 262),
    (351, 258), (351, 242), (355, 239), (385, 238), (385, 371),
    (279, 371),
]
DESK = [
    (0, 341), (136, 344), (139, 350), (154, 350), (172, 351),
    (190, 349), (210, 347), (225, 347), (245, 349), (260, 350),
    (277, 349), (312, 350), (335, 350), (385, 352), (385, 371), (0, 371),
]
JOY_FACE = [
    (131, 129), (149, 109), (183, 105), (215, 111), (242, 122),
    (258, 136), (251, 166), (232, 180), (209, 185), (172, 182),
    (148, 175), (133, 153),
]
GULP_HEAD = [
    (60, 74), (335, 74), (337, 237), (307, 248), (279, 241),
    (254, 231), (221, 224), (182, 216), (143, 213), (118, 211),
    (90, 236), (61, 237),
]

# Inside the settled cream torso, below the cheek line and to the
# right of the flask until its base clears the lower belly.
FADE_BELLY = [
    (181, 229), (222, 226), (249, 231), (252, 248), (251, 277),
    (249, 310), (245, 339), (144, 339), (125, 326), (118, 296),
    (120, 268), (169, 268), (182, 257),
]
LOWER_IN_BELLY = [
    (121, 210), (210, 205), (242, 211), (247, 243), (248, 285),
    (242, 339), (143, 339), (124, 331), (113, 296), (104, 251),
]
LOWER_POSES = {
    "Y_lower_in_grey": ("044-Y_lower_in.png", LOWER_IN_BELLY),
    "Y_lower_out_grey": ("047-Y_lower_out.png", FADE_BELLY),
}
FADE_SOURCES = ("Y_fade_1", "Y_fade_2", "Y_fade_3")
# Registered donor rectangles and per-tuft translation to the intended wall positions.
SHED_WINDOWS = {
    "Y_shed_1": (((20, 146, 65, 200), (22, 1)),
                 ((325, 170, 378, 225), (-26, -2)),
                 ((310, 224, 342, 255), (-11, -3))),
    "Y_shed_2": (((22, 147, 65, 197), (-4, -2)),
                 ((331, 173, 376, 223), (4, -3)),
                 ((310, 225, 341, 251), (8, -5))),
    "Y_shed_3": (((22, 150, 49, 185), (0, 0)),
                 ((350, 171, 381, 208), (0, 0)),
                 ((327, 221, 349, 242), (0, 0))),
}
# Settled orange silhouette edges alongside the three wall corridors.
LEFT_WALL = [(0, 130), (114, 130), (99, 146), (87, 164), (81, 184),
             (81, 201), (85, 219), (0, 219)]
RIGHT_WALL = [(304, 155), (385, 155), (385, 265), (303, 265),
              (305, 253), (302, 245), (294, 242), (301, 230),
              (307, 214), (307, 196), (303, 182), (294, 170)]
TRACK = ((0, "original_clean"), (10, "Y_gulp_in"), (14, "Y_gulp"),
         (30, "Y_gulp_in"), (34, "Y_lower_in_grey"), (39, "Y_lower_out_grey"),
         (44, "Y_fade_1_clean"), (52, "Y_shed_1"), (64, "Y_shed_2"),
         (76, "Y_shed_3"), (86, "Y_young_joy"), (92, "Y_young"),
         (116, "Y_young_joy"), (125, "Y_young"))
MOMENTS = {0: "original_clean", 10: "Y_gulp_in", 14: "Y_gulp",
           34: "Y_lower_in_grey", 39: "Y_lower_out_grey", 44: "Y_fade_1_clean",
           52: "Y_shed_1", 64: "Y_shed_2", 76: "Y_shed_3",
           86: "Y_young_joy", 92: "Y_young", 137: "end-young"}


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


def union(*contours):
    matte = Image.new("L", SIZE)
    for contour in contours:
        matte = ImageChops.lighter(matte, polygon(contour))
    return matte


def pose_masks():
    props = union(BOOKS, GLASS, DESK)
    available = ImageChops.subtract(union(HAMSTER, *MAGIC), props)
    wall = ImageChops.subtract(union(LEFT_WALL, RIGHT_WALL), props)
    return available, wall


def composite_shedding(plate, base, windows, wall, *, dense=False):
    result = base.copy()
    changed = Image.new("L", SIZE)
    for (left, top, right, bottom), (dx, dy) in windows:
        source = (left, top, right, bottom)
        target = (left + dx, top + dy, right + dx, bottom + dy)
        corners = [(target[0], target[1]), (target[2] - 1, target[1]),
                   (target[2] - 1, target[3] - 1), (target[0], target[3] - 1)]
        matte = feather(ImageChops.darker(polygon(corners), wall), 3, 2)
        paint = plate.crop(source)
        if dense:
            # Isolate the painted silver strands from the saturated gold wall.
            red, _, blue = paint.split()
            silver = ImageChops.subtract(red, blue).point(
                lambda value: max(0, min(255, (97 - value) * 5))
            )
            local_matte = ImageChops.multiply(matte.crop(target), silver)
            matte = Image.new("L", SIZE)
            matte.paste(local_matte, target)
        elif dx or dy:
            # Move the painted difference relative to the clean source wall.
            # The destination keeps its own golden wall color and texture.
            channels = [
                ImageMath.lambda_eval(
                    lambda images: images["dst"] + images["paint"] - images["wall"],
                    dst=dst, paint=ink, wall=background,
                ).convert("L")
                for dst, ink, background in zip(
                    base.crop(target).split(), paint.split(), base.crop(source).split()
                )
            ]
            paint = Image.merge("RGB", channels)
        result.paste(paint, target, matte.crop(target))
        changed = ImageChops.lighter(changed, matte)
    return result, changed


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


def verify_fade(natives, belly):
    youthful = natives["Y_young_joy"]
    stages = ("Y_fade_1_clean", "Y_shed_1", "Y_shed_2", "Y_shed_3", "Y_young_joy")
    means = []
    for name in stages:
        difference = ImageChops.difference(youthful, natives[name])
        means.append(sum(ImageStat.Stat(difference, belly).mean) / 3)
    print("FADE_BELLY: " + " > ".join(f"{value:.3f}" for value in means[:4])
          + f" = {means[4]:.3f}")
    assert means[0] > means[1] > means[2] > means[3] == means[4] == 0, means


def main():
    p0 = load_rgb(STORYBOARD).crop(CROP)
    available, wall = pose_masks()
    scene_mask = feather(available, 3, 2)
    base_display = display(p0)
    joy = feather(polygon(JOY_FACE), 5, 2)
    gulp = ImageChops.multiply(scene_mask, feather(polygon(GULP_HEAD), 5, 4))
    belly = polygon(FADE_BELLY)
    belly_matte = feather(belly, 3, 2)
    magic = union(*MAGIC[:3])
    clean_magic_matte = ImageChops.darker(feather(magic, 3, 2), available)

    def registered(name):
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, registration = register(p0, donor)
        print(f"{name}: scale percent delta, x, y = {registration}")
        return plate

    young = Image.composite(registered("Y_young"), p0, scene_mask)
    young_joy = Image.composite(registered("Y_young_joy"), young, joy)
    natives = {"Y_young": young, "Y_young_joy": young_joy}

    def clean_magic(pose):
        return Image.composite(young, pose, clean_magic_matte)

    natives["original_clean"] = clean_magic(p0)
    for name in ("Y_gulp_in", "Y_gulp"):
        natives[name] = clean_magic(Image.composite(registered(name), p0, gulp))
    for name, (previous_name, contour) in LOWER_POSES.items():
        previous = load_rgb(ROOT.parent / "phase7.1" / "keyframes" / previous_name)
        zone = union(contour, *MAGIC[:3])
        local_matte = ImageChops.multiply(scene_mask, feather(zone, 3, 2))
        natives[name] = clean_magic(Image.composite(registered(name), previous, local_matte))

    fade_1, fade_2, fade_3 = (
        Image.composite(registered(name), young_joy, belly_matte) for name in FADE_SOURCES
    )
    natives["Y_fade_1_clean"] = clean_magic(fade_1)
    shed_masks = {}
    for (name, boxes), base in zip(SHED_WINDOWS.items(), (fade_2, fade_3, young_joy)):
        natives[name], shed_masks[name] = composite_shedding(
            registered(name), base, boxes, wall, dense=name == "Y_shed_1"
        )

    def display_fixed(matte):
        # Restrict the resampled output to the same change footprint.
        return display(fixed_pixels(matte), Image.Resampling.NEAREST)

    scene = ImageChops.lighter(available, wall)
    scene_fixed = fixed_pixels(scene)
    scene_fixed_display = display_fixed(scene)
    props = union(BOOKS, GLASS, DESK)
    props_display = display(props, Image.Resampling.NEAREST)
    rendered = {}
    for name, native in natives.items():
        assert_fixed(p0, native, scene_fixed)
        assert_fixed(p0, native, props)
        frame = Image.composite(base_display, display(native), scene_fixed_display)
        assert_fixed(base_display, frame, scene_fixed_display)
        assert_fixed(base_display, frame, props_display)
        rendered[name] = frame

    for name in ("Y_fade_1_clean", *SHED_WINDOWS):
        changes = ImageChops.lighter(belly_matte, shed_masks.get(name, belly_matte))
        assert_fixed(young_joy, natives[name], fixed_pixels(changes))
        fixed_display = display_fixed(changes)
        rendered[name] = Image.composite(rendered["Y_young_joy"], rendered[name], fixed_display)
        assert_fixed(rendered["Y_young_joy"], rendered[name], fixed_display)
        assert_fixed(base_display, rendered[name], props_display)

    verify_fade(natives, belly)
    natives["end-young"] = natives["Y_young"]
    rendered["end-young"] = rendered["Y_young"]
    frames = []
    for (start, name), (end, _) in zip(TRACK, (*TRACK[1:], (COUNT, None))):
        frames.extend([rendered[name]] * (end - start))
    assert len(frames) == COUNT
    assert frames[-1].tobytes() == rendered["Y_young"].tobytes()
    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, name in MOMENTS.items():
        natives[name].save(native_dir / f"{index:03}-{name}.png", optimize=True)
    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", [(f"{index:03} | {index / FPS:.2f} s | {name}", rendered[name])
                                    for index, name in MOMENTS.items()])
    print("138 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
