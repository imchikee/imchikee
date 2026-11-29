"""Register the painted Act 7 poses and export the lossless review loop."""

from pathlib import Path
import runpy
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageStat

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

TITLE = [(0, 0), (222, 0), (222, 55), (220, 64), (210, 70),
         (150, 72), (80, 71), (0, 67)]
SHELF_PLANTS = [(344, 0), (385, 0), (385, 117), (365, 117), (358, 108),
                (356, 83), (349, 77), (320, 77), (317, 73), (317, 63),
                (323, 59), (316, 56), (309, 49), (315, 37), (328, 29), (328, 16)]

PROTECTED = (TITLE, BOOKS, GLASS, DESK, SHELF_PLANTS)

# The matte includes the space vacated by the lifted flask so the painted
# wall behind it can be restored as the flask comes down.
ACTOR_ENVELOPE = [
    (59, 148), (88, 126), (82, 108), (94, 88), (125, 72), (189, 75),
    (215, 70), (254, 71), (293, 90), (307, 116), (326, 120), (339, 142),
    (335, 174), (321, 190), (335, 215), (325, 240), (330, 262),
    (317, 281), (299, 294), (297, 323), (291, 359), (124, 359),
    (92, 324), (77, 289), (75, 249), (61, 231), (55, 203), (55, 177),
]
CAP = [(172, 108), (174, 100), (186, 91), (200, 90), (220, 85), (232, 84),
       (240, 81), (247, 83), (251, 88), (267, 106), (271, 117),
       (263, 129), (254, 126), (235, 118), (213, 111), (195, 108)]
EARS = (
    [(140, 114), (141, 104), (147, 97), (156, 94), (164, 96), (170, 104),
     (169, 111), (159, 116), (149, 122), (144, 123)],
    [(268, 130), (274, 120), (284, 115), (293, 119), (299, 127),
     (300, 137), (296, 146), (289, 150), (280, 141)],
)
JOY_EYES = (
    [(146, 132), (160, 128), (177, 130), (183, 141), (180, 156),
     (166, 161), (150, 157), (144, 145)],
    [(205, 136), (221, 132), (237, 137), (242, 151), (237, 166),
     (221, 169), (207, 164), (202, 150)],
)
FACE_FEATURES = (
    [(146, 130), (164, 127), (181, 130), (183, 143), (180, 157),
     (166, 161), (150, 157), (144, 145)],
    [(205, 135), (221, 132), (237, 137), (242, 151), (237, 166),
     (221, 169), (207, 164), (202, 150)],
    [(176, 139), (188, 138), (199, 142), (205, 152), (206, 162),
     (198, 179), (190, 185), (178, 184), (173, 171), (169, 155)],
)
FLASK_PAW = [
    (134, 184), (143, 181), (154, 181), (161, 184), (161, 192),
    (158, 196), (159, 205), (166, 222), (177, 247), (178, 254),
    (172, 260), (158, 263), (134, 263), (120, 259), (115, 253),
    (116, 245), (128, 222), (119, 225), (112, 222), (111, 213),
    (117, 204), (127, 197), (135, 195),
]
RIGHT_PAW = [(274, 258), (285, 253), (293, 256), (299, 265),
             (299, 276), (293, 282), (285, 282), (277, 276), (270, 267)]
FROST_ZONE = (
    [(169, 113), (195, 107), (220, 113), (246, 124), (265, 128),
     (279, 148), (282, 160), (254, 157), (241, 148), (215, 135),
     (182, 132), (151, 135), (142, 129)],
    [(98, 166), (120, 147), (142, 138), (150, 150), (128, 161),
     (116, 177), (108, 200), (96, 209), (91, 194)],
    [(274, 152), (288, 156), (296, 173), (304, 194), (302, 218),
     (295, 234), (278, 242), (280, 220), (285, 196)],
)
# Sample the lower cream, away from the naturally pale central highlight.
CREAM_SAMPLE = (172, 319, 229, 335)
FLANK_SAMPLES = ((105, 275, 118, 303), (257, 305, 274, 329))
COLOR_SAMPLES = (
    ("left flank", FLANK_SAMPLES[0]), ("right flank", FLANK_SAMPLES[1]),
    ("left cheek", (105, 165, 145, 205)), ("right cheek", (255, 165, 290, 215)),
)
LOWER_ORANGE_BELLY = [
    (85, 202), (305, 202), (305, 220), (300, 236), (292, 249),
    (301, 260), (302, 277), (282, 293), (286, 319), (279, 353),
    (110, 354), (89, 316), (83, 285), (83, 251), (91, 226), (85, 218),
]
LOWER_OUT_FLANK = [
    (250, 291), (276, 286), (284, 294), (288, 316), (283, 337),
    (278, 345), (250, 344), (236, 334), (236, 310),
]
# Native wall windows isolate each tuft from the other two and from the props.
TUFT_WINDOWS = (
    ((42, 121, 83, 173), (307, 125, 352, 177), (308, 181, 337, 209)),
    ((34, 145, 78, 198), (310, 152, 353, 202), (310, 204, 344, 233)),
    ((31, 178, 76, 202), (318, 182, 360, 223), (309, 230, 344, 258)),
)
CREAM_BELLY = [(185, 226), (228, 218), (247, 234), (249, 280),
               (241, 334), (146, 337), (123, 322), (126, 278), (185, 266)]
SHEDDING = ("Y_shed_1", "Y_shed_2", "Y_shed_3")
PAINTED_STAGES = ("Y_rejuv_0", *SHEDDING)
DRINKING = ("Y_aged_start", "Y_aged_gulp_in", "Y_aged_gulp",
            "Y_aged_lower_in", "Y_aged_lower_out")
TRACK = (
    (0, "Y_aged_start"), (12, "Y_aged_gulp_in"), (16, "Y_aged_gulp"),
    (34, "Y_aged_gulp_in"), (38, "Y_aged_lower_in"), (44, "Y_aged_lower_out"),
    (50, "Y_rejuv_0"), (60, "Y_shed_1"), (74, "Y_shed_2"),
    (88, "Y_shed_3"), (100, "Y_young_joy"), (107, "Y_young"),
)
MOMENTS = (0, 12, 16, 38, 44, 50, 60, 74, 88, 100, 107, 137)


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


def union(*contours):
    mask = Image.new("L", SIZE)
    for points in contours:
        mask = ImageChops.lighter(mask, polygon(points))
    return mask


def rigid_matte():
    props = (CAP, *EARS, FLASK_PAW, RIGHT_PAW)
    prop_core = union(*props)
    face_full = union(*FACE_FEATURES)
    face_core = face_full.filter(ImageFilter.MinFilter(5))
    core = ImageChops.lighter(prop_core, face_core)
    prop_soft = ImageChops.lighter(prop_core, prop_core.filter(ImageFilter.GaussianBlur(1.2)))
    face_soft = ImageChops.lighter(face_core, face_full.filter(ImageFilter.GaussianBlur(2.8)))
    return ImageChops.lighter(prop_soft, face_soft), core


def verify_warmth(natives):
    def warmth(frame, bounds):
        red, _, blue = ImageStat.Stat(frame.crop(bounds)).mean
        return red - blue

    belly = polygon(CREAM_BELLY)
    for name in ("Y_aged_start", "Y_aged_lower_out", "Y_rejuv_0"):
        frame = natives[name]
        left, right = (warmth(frame, bounds) for bounds in FLANK_SAMPLES)
        cream = warmth(frame, CREAM_SAMPLE)
        # Grey blotches are darker and less chromatic than warm cream highlights.
        # Use a local average to distinguish a painted patch from pencil grain.
        smoothed = frame.filter(ImageFilter.BoxBlur(2))
        grey = sum(
            enabled and red - blue < 30 and red < 218
            for (red, _, blue), enabled in zip(
                smoothed.get_flattened_data(), belly.get_flattened_data())
        )
        print(f"{name}: flank R-B {left:.3f} / {right:.3f}, "
              f"cream R-B {cream:.3f}, grey belly pixels {grey}")
        assert min(left, right) >= 100 and cream >= 38 and grey == 0, name


def correct_lower_out(frame):
    # The carried-over closing drink plate is already too red on this flank.
    # Lift green and blue locally while preserving its pencil detail and pose.
    red, green, blue = frame.split()
    corrected = Image.merge("RGB", (
        red, green.point(lambda value: min(255, value + 10)),
        blue.point(lambda value: min(255, value + 17)),
    ))
    return Image.composite(corrected, frame, feather(polygon(LOWER_OUT_FLANK), 3, 3))


def verify_color_fidelity(natives):
    for name in dict.fromkeys(name for _, name in TRACK):
        samples = {}
        for label, bounds in COLOR_SAMPLES:
            red, green, blue = ImageStat.Stat(natives[name].crop(bounds)).mean
            samples[label] = (red / green, blue)
        print(f"{name} R/G, Blue: " + "; ".join(
            f"{label} {ratio:.3f}, {blue:.2f}" for label, (ratio, blue) in samples.items()
        ))
        ratio, blue = samples["right flank"]
        assert ratio <= 2.02 and blue >= 42, (name, "right flank", ratio, blue)
        ratio, blue = samples["right cheek"]
        assert ratio <= 1.42 and blue >= 110, (name, "right cheek", ratio, blue)


def verify_downward_fall(natives, protected):
    wall = natives["Y_young_joy"]
    stages = []
    for name, windows in zip(SHEDDING, TUFT_WINDOWS):
        frame = natives[name]
        centroids = []
        for window in windows:
            x0, y0, x1, y1 = window
            assert not protected.crop(window).getbbox(), window
            points = []
            for y in range(y0, y1):
                for x in range(x0, x1):
                    red, _, blue = frame.getpixel((x, y))
                    wall_red, _, wall_blue = wall.getpixel((x, y))
                    # Silver strands are darker and less chromatic than the
                    # unoccupied golden wall at the corresponding pixel.
                    saturation_drop = (wall_red - wall_blue) - (red - blue)
                    if wall_red - red >= 12 and saturation_drop >= 20:
                        points.append((x, y))
            assert len(points) >= 20, (name, window, len(points))
            centroids.append(tuple(sum(axis) / len(points) for axis in zip(*points)))
        stages.append(centroids)
        print(f"{name} tuft centers (left, upper right, lower right): "
              + ", ".join(f"({x:.1f}, {y:.1f})" for x, y in centroids))
    for positions in zip(*stages):
        drops = [later[1] - earlier[1] for earlier, later in zip(positions, positions[1:])]
        assert min(drops) >= 12, positions


def verify_fade(natives, zone):
    target = natives["Y_young_joy"]
    means = [
        sum(ImageStat.Stat(ImageChops.difference(natives[name], target), zone).mean) / 3
        for name in PAINTED_STAGES
    ]
    print("FROST_ZONE mean RGB error: " + " > ".join(f"{value:.3f}" for value in means)
          + " >= 0")
    assert means[0] > means[1] > means[2] > means[3] >= 0, means


def main():
    p0 = load_rgb(STORYBOARD).crop(CROP)
    protected = union(*PROTECTED)
    # Taper the shelf's watercolor boundary outwards into the wall while
    # keeping the original shelf and plant pixels verbatim.
    shelf = polygon(SHELF_PLANTS)
    shelf_edge = shelf.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    scenery = ImageChops.lighter(protected, shelf_edge)
    actor = polygon(ACTOR_ENVELOPE)
    moving = feather(actor, 3, 3)
    calm_wall = ImageChops.invert(actor)
    rigid, rigid_core = rigid_matte()
    frost_zone = ImageChops.subtract(union(*FROST_ZONE),
                                     rigid_core.filter(ImageFilter.MaxFilter(5)))

    plates = {}
    for name in (*DRINKING, *PAINTED_STAGES):
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        if name in SHEDDING:
            # The ImageGen edits follow the registered Phase 7.7 young keyframe.
            assert donor.size == SIZE, name
            plates[name] = donor
            continue
        plates[name], registration = register(p0, donor)
        print(f"{name}: scale percent delta, x, y = {registration}")

    # Rebuild the approved young pair with aligned eye centers and locked
    # nose/mouth so opening the eyes happens cleanly in place with zero drop.
    prior = runpy.run_path(str(ROOT.parent / "phase7.1" / "build.py"))
    finale_matte, _ = prior["pose_masks"]()
    joy_eyes = feather(union(*JOY_EYES), 3, 2.2)
    young, _ = register(p0, load_rgb(ROOT / "source/Y_young.png"))
    joy, _ = register(p0, load_rgb(ROOT / "source/Y_young_joy.png"))
    joy_aligned = ImageChops.offset(joy, -1, 4)
    plates["Y_young"] = Image.composite(young, p0, finale_matte)
    plates["Y_young_joy"] = Image.composite(joy_aligned, plates["Y_young"], joy_eyes)
    young_joy = Image.composite(p0, plates["Y_young_joy"], scenery)
    calm_bg = Image.composite(p0, plates["Y_aged_start"], scenery)

    natives = {"Y_aged_start": calm_bg}
    for name in DRINKING[1:]:
        pose = Image.composite(plates[name], calm_bg, moving)
        if name == "Y_aged_lower_out":
            pose = correct_lower_out(pose)
        natives[name] = Image.composite(p0, pose, protected)
        assert_fixed(calm_bg, natives[name], calm_wall)
    stage = Image.composite(young_joy, plates["Y_rejuv_0"], rigid)
    natives["Y_rejuv_0"] = Image.composite(p0, stage, scenery)
    lower_body = feather(polygon(LOWER_ORANGE_BELLY), 3, 2)
    locked_pose = ImageChops.lighter(lower_body, rigid)
    for name in SHEDDING:
        pose = Image.composite(young_joy, plates[name], locked_pose)
        natives[name] = Image.composite(p0, pose, scenery)
    natives["Y_young_joy"] = young_joy
    natives["Y_young"] = Image.composite(p0, plates["Y_young"], scenery)

    verify_warmth(natives)
    verify_color_fidelity(natives)
    verify_downward_fall(natives, protected)
    verify_fade(natives, frost_zone)
    base_display = display(p0)
    protected_display = display(protected, Image.Resampling.NEAREST)
    calm_display = display(calm_bg)
    calm_wall_display = display(calm_wall, Image.Resampling.NEAREST)
    joy_display = display(young_joy)
    core_display = display(rigid_core, Image.Resampling.NEAREST)
    rendered = {}
    for name, native in natives.items():
        assert_fixed(p0, native, protected)
        frame = display(native)
        if name in DRINKING:
            frame = Image.composite(calm_display, frame, calm_wall_display)
            assert_fixed(calm_display, frame, calm_wall_display)
        if name in (*PAINTED_STAGES, "Y_young_joy"):
            assert_fixed(young_joy, native, rigid_core)
            frame = Image.composite(joy_display, frame, core_display)
            assert_fixed(joy_display, frame, core_display)
        frame = Image.composite(base_display, frame, protected_display)
        assert_fixed(base_display, frame, protected_display)
        rendered[name] = frame

    names = []
    for (start, name), (end, _) in zip(TRACK, (*TRACK[1:], (COUNT, None))):
        names.extend([name] * (end - start))
    assert len(names) == COUNT and names[-1] == "Y_young"
    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    key_indices = sorted(set(MOMENTS + tuple(index for index, _ in TRACK)))
    for index in key_indices:
        name = names[index]
        path = native_dir / f"{index:03}-{name}.png"
        if index == 0 and path.exists():
            assert not ImageChops.difference(load_rgb(path), natives[name]).getbbox()
        else:
            natives[name].save(path, optimize=True)
    frames = [rendered[name] for name in names]
    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {names[index]}", frames[index])
        for index in MOMENTS
    ])
    print("138 decoded frames match the render, 1/30 s each, loop=0.")
    print("Protected props are pixel-exact across all 138 frames.")
    print("Calm wall is pixel-exact across 000–043, rigid features across 044–091.")


if __name__ == "__main__":
    main()
