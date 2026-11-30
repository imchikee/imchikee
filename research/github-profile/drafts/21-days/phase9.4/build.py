"""Register the ImageGen-painted Act 9 poses and export the forward five-beat sequence."""

from pathlib import Path
import json
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source"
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

# The new slump clears the left side of the book and raises stars above the
# original silhouette. The crossing also travels across the middle wall.
ACTION = [
    (36, 320), (33, 265), (41, 230), (42, 180), (47, 155), (61, 144),
    (77, 130), (106, 126), (132, 131), (163, 126), (190, 110), (204, 99), (211, 86), (230, 78), (251, 80), (269, 71), (302, 73),
    (320, 86), (336, 93), (350, 93), (368, 109), (372, 143), (382, 156),
    (385, 183), (385, 265), (371, 285), (307, 328), (248, 333),
    (220, 334), (167, 335), (140, 341), (110, 337), (84, 330), (58, 326),
]

READING_FACE = [
    (81, 207), (98, 185), (148, 184), (174, 193), (189, 216),
    (187, 244), (170, 253), (123, 265), (98, 250), (77, 251),
]
SURPRISE_MARKS = [(45, 206), (45, 154), (89, 144), (90, 163), (83, 206)]
RETRACTED_PROP = [
    (226, 203), (254, 200), (279, 188), (320, 191), (345, 220),
    (338, 247), (318, 255), (279, 251), (259, 260), (235, 250),
]
# The crossing has already uncovered the shelf. Cover the full left seated
# silhouette so none of E_duck_gone's reader or puff leaks through, while
# hugging the hopping hamster, motion curves, hind feet, and chair on the
# top-right and bottom-right so the surrounding restored wall stays uniform.
CROSSING = [
    (35, 165), (95, 145), (108, 122), (132, 116), (162, 112),
    (204, 112), (236, 128), (262, 136), (290, 152), (304, 178),
    (302, 202), (301, 226), (293, 250), (268, 256), (266, 266),
    (277, 282), (279, 328), (222, 344), (35, 344),
]
# The hopping hamster's left ear rises above the original action sweep.
CROSSING_EAR = [(102, 141), (104, 113), (153, 113), (170, 131), (166, 145)]
# The two stage masks have room for the whole painted silhouette; the
# overlaps are on the wall and chair rather than across a paw or ear.
FALL_STAGE = [
    (36, 101), (228, 101), (224, 162), (209, 194), (192, 215),
    (178, 216), (175, 244), (202, 249), (226, 269), (246, 273),
    (270, 307), (280, 326), (280, 349), (36, 349),
]
FALL_READER = [
    (197, 146), (230, 128), (260, 115), (297, 118), (326, 138),
    (339, 149), (347, 167), (365, 193), (368, 218), (370, 247),
    (370, 322), (274, 322), (261, 290), (242, 272), (221, 269),
    (208, 247), (178, 251), (159, 240), (165, 217), (189, 205),
    (189, 183),
]
# The middle beats share one unheld book. The cut follows its pages at the
# left so the small falling cap and ear stay behind them.
UNHELD_BOOK = [
    (45, 259), (53, 256), (66, 255), (86, 257), (111, 263), (128, 278),
    (144, 271), (170, 263), (196, 261), (217, 261), (225, 269),
    (227, 325), (218, 333), (152, 336), (128, 340), (65, 327), (57, 323),
]
DIZZY_RELEASE = [
    (221, 300), (242, 299), (257, 303), (258, 321),
    (252, 330), (225, 331), (222, 322),
]
SETTLING_HEAD = [
    (43, 189), (51, 183), (80, 176), (93, 153), (120, 147),
    (148, 131), (179, 132), (200, 142), (216, 154), (236, 157),
    (246, 174), (249, 198), (254, 226), (252, 252), (230, 256),
    (209, 249), (188, 253), (166, 260), (139, 271), (124, 271),
    (104, 260), (83, 253), (55, 251), (50, 244),
]

POKE_REAR = [
    (184, 139), (197, 115), (210, 91), (242, 79), (269, 72),
    (308, 72), (357, 92), (370, 109), (376, 142), (385, 179),
    (385, 266), (331, 277), (316, 297), (297, 324), (263, 327),
    (257, 283), (248, 256), (235, 233), (236, 213), (235, 185),
    (220, 171), (203, 163), (191, 153),
]
POKE_EAR = [(93, 169), (98, 157), (115, 155), (128, 160), (123, 177), (97, 181)]
SLIDING = [
    (36, 183), (50, 146), (77, 135), (131, 129), (165, 135),
    (181, 121), *ACTORS[8:29], (82, 333), (37, 329),
]
SLIDING_READER = [
    (118, 161), (137, 165), (153, 176), (166, 178), (173, 189), (169, 206),
    (171, 217), (183, 227), (199, 240), (213, 256), (220, 266),
    (150, 266), (120, 260), (88, 254), (58, 253), (45, 255),
    (40, 248), (47, 234), (61, 217), (56, 203), (62, 185),
    (77, 180), (89, 182), (96, 169),
]
SLIDING_WALL_TOP = [(36, 130), (186, 130), (184, 214), (36, 214)]
SLIDING_WALL_BOT = [(36, 214), (110, 214), (72, 326), (36, 326)]
LAUNCH = [
    (40, 192), (65, 184), (85, 168), (96, 151), (124, 148),
    (137, 134), (157, 131), (174, 128), (195, 120), (224, 121),
    (240, 150), (265, 150), (282, 156), (308, 171), (317, 198),
    (315, 243), (309, 266), (291, 275), (281, 282), (284, 323),
    (245, 337), (128, 343), (39, 330),
]
LAUNCH_ACTOR = [
    (78, 226), (104, 213), (112, 194), (131, 171), (138, 138),
    (152, 127), (177, 127), (200, 117), (230, 117), (254, 143),
    (270, 148), (286, 150), (308, 157), (325, 187), (325, 230),
    (321, 247), (313, 263), (302, 269), (260, 264), (229, 265),
    (185, 259), (162, 262), (136, 263), (126, 249), (92, 249),
    (79, 245),
]
LANDING = [
    (49, 183), (83, 167), (96, 146), (121, 139), (139, 133),
    (168, 126), (198, 125), (220, 146), (240, 154), (251, 174),
    (244, 203), (255, 220), (257, 263), (280, 275), (287, 321),
    (245, 333), (155, 340), (79, 335), (42, 327), (42, 248),
    (53, 219),
]
LANDING_PAW_TIPS = (
    [(49, 251), (53, 246), (67, 246), (75, 252), (75, 259),
     (68, 265), (60, 268), (53, 266), (49, 260)],
    [(199, 258), (203, 252), (218, 250), (229, 256), (229, 267),
     (224, 273), (213, 274), (204, 270), (200, 265)],
)
LANDING_DESK_EDGE = [(38, 281), (49, 280), (65, 323), (57, 329), (36, 328)]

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
    (0, "A_sneak"), (18, "B_poke_reach"), (23, "P0"), (41, "A_ko_dizzy"),
    (54, "B_ko_sliding"), (60, "A_ko_fall_out"), (68, "B_hop_launch"),
    (73, "A_step_takeover"), (79, "B_hop_land"), (84, "A_settle_grab"),
    (93, "E_seated_proud"), (129, "E_seated_blink"), (137, "E_seated_proud"),
)
MOMENTS = TRACK[:-1]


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


def pose_mask(*outlines):
    editable = Image.new("L", SIZE)
    for outline in outlines:
        editable = ImageChops.lighter(editable, polygon(outline))
    protected = ImageChops.invert(editable)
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
    cost, scale, dx, dy = min(candidates)
    return fit(donor, scale, dx, dy), (scale, dx, dy), cost


def display(native, resampler=Image.Resampling.LANCZOS):
    # xMidYMin slice fills the width here. Keep the top edge fixed and
    # crop the excess height from the bottom.
    visible_height = DISPLAY[1] * SIZE[0] / DISPLAY[0]
    return native.resize(DISPLAY, resampler, box=(0, 0, SIZE[0], visible_height))


def assert_fixed(base, frame, fixed):
    difference = ImageChops.difference(base, frame)
    assert not ImageChops.multiply(difference, fixed.convert("RGB")).getbbox()


def finish_pose(p0, base_display, native, editable, holdouts):
    fixed = fixed_pixels(editable)
    assert_fixed(p0, native, fixed)
    assert_fixed(p0, native, holdouts)
    # Lanczos can sample across a mask edge. Restore hard-protected RGB
    # after resizing as well, on the same xMidYMin slice.
    fixed_display = display(fixed, Image.Resampling.NEAREST)
    frame = Image.composite(base_display, display(native), fixed_display)
    assert_fixed(base_display, frame, fixed_display)
    assert_fixed(base_display, frame, display(holdouts, Image.Resampling.NEAREST))
    return frame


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


def verify_mp4():
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,pix_fmt,width,height,r_frame_rate,avg_frame_rate,nb_read_frames,duration",
        "-of", "json", str(ROOT / "preview.mp4"),
    ])
    video, = json.loads(probe)["streams"]
    assert (video["codec_name"], video["pix_fmt"]) == ("h264", "yuv444p"), video
    assert (video["width"], video["height"]) == DISPLAY, video
    assert video["r_frame_rate"] == video["avg_frame_rate"] == f"{FPS}/1", video
    assert int(video["nb_read_frames"]) == COUNT, video
    assert float(video["duration"]) == COUNT / FPS, video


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


def compose():
    p0 = load_rgb(SOURCE / "P0.png")
    assert p0.size == SIZE
    scene_mask, protected = pose_mask(ACTION, ACTORS)
    legacy_mask, _ = pose_mask(ACTORS)
    base_display = display(p0)
    natives = {"P0": p0}
    rendered = {"P0": base_display}
    seated_mask = ImageChops.darker(legacy_mask, feather(polygon(SEATED), 3, 3))
    face_mask = ImageChops.darker(seated_mask, feather(polygon(FACE), 3, 2))
    crossing_scene, crossing_protected = pose_mask(ACTION, ACTORS, CROSSING_EAR)
    sneak_mask = Image.new("L", SIZE)
    for contour in (READING_FACE, SURPRISE_MARKS, RETRACTED_PROP):
        sneak_mask = ImageChops.lighter(sneak_mask, feather(polygon(contour), 3, 2))
    sneak_mask = ImageChops.darker(scene_mask, sneak_mask)
    settling_mask = ImageChops.darker(scene_mask, feather(polygon(SETTLING_HEAD), 3, 2))
    crossing_mask = ImageChops.darker(crossing_scene, feather(polygon(CROSSING), 3, 3))
    falling_stage = ImageChops.darker(scene_mask, feather(polygon(FALL_STAGE), 3, 3))
    shifted_pile = Image.new("L", SIZE)
    shifted_pile.paste(polygon(BOOK_PILE), (-12, 0))
    falling_reader = ImageChops.darker(
        scene_mask, feather(ImageChops.subtract(polygon(FALL_READER), shifted_pile), 3, 2)
    )
    unheld_book_mask = ImageChops.darker(scene_mask, feather(polygon(UNHELD_BOOK), 3, 2))
    release_mask = ImageChops.darker(scene_mask, feather(polygon(DIZZY_RELEASE), 3, 2))
    pose_layers = (
        ("E_duck_gone", "P0", legacy_mask, ANCHORS),
        ("E_seated_proud", "E_duck_gone", seated_mask, DESK_ANCHORS),
        ("E_seated_blink", "E_seated_proud", face_mask, DESK_ANCHORS),
        ("A_sneak", "P0", sneak_mask, ANCHORS),
        ("A_step_takeover", "E_duck_gone", crossing_mask, DESK_ANCHORS),
        ("A_ko_dizzy", "P0", scene_mask, ANCHORS),
        ("A_ko_fall_out", "E_duck_gone", scene_mask, ANCHORS),
        ("A_settle_grab", "E_seated_proud", settling_mask, DESK_ANCHORS),
    )
    for name, background, matte, anchors in pose_layers:
        donor = load_rgb(SOURCE / f"{name}.png")
        plate, registration, cost = register(p0, donor, anchors)
        print(f"{name} | scale delta %, x, y = {registration} | edge cost {cost:.3f}")
        if name == "A_ko_fall_out":
            native = Image.composite(plate, natives[background], falling_stage)
            shifted = Image.new("RGB", SIZE)
            shifted.paste(plate, (-12, 0))
            native = Image.composite(shifted, native, falling_reader)
        else:
            native = Image.composite(plate, natives[background], matte)
        if name in {"A_ko_dizzy", "A_ko_fall_out"}:
            native = Image.composite(natives["A_step_takeover"], native, unheld_book_mask)
        if name == "A_ko_dizzy":
            # Keep the painted paw legible beside the shared, wider book.
            shifted = Image.new("RGB", SIZE)
            shifted.paste(plate, (14, -6))
            native = Image.composite(shifted, native, release_mask)
        assert_fixed(natives[background], native, fixed_pixels(matte))
        if name == "A_step_takeover":
            editable, holdouts = crossing_scene, crossing_protected
        else:
            editable, holdouts = scene_mask, protected
        frame = finish_pose(p0, base_display, native, editable, holdouts)
        natives[name], rendered[name] = native, frame

    for name, background, outlines in (
        ("B_poke_reach", "A_sneak", (POKE_REAR, POKE_EAR)),
        ("B_ko_sliding", "A_ko_dizzy", (SLIDING,)),
        ("B_hop_launch", "E_duck_gone", (LAUNCH,)),
        ("B_hop_land", "E_duck_gone", (LANDING,)),
    ):
        matte, _ = pose_mask(*outlines)
        if name in {"B_hop_launch", "B_hop_land"}:
            editable, holdouts = crossing_scene, crossing_protected
        else:
            editable, holdouts = scene_mask, protected
        matte = ImageChops.darker(matte, editable)
        plate, registration, cost = register(p0, load_rgb(SOURCE / f"{name}.png"))
        print(f"{name} | scale delta %, x, y = {registration} | edge cost {cost:.3f}")
        if name == "B_hop_launch":
            # Align the painted launch beat without moving the room and chair.
            shifted = Image.new("RGB", SIZE)
            shifted.paste(plate, (-9, 5))
            plate = Image.composite(shifted, plate, feather(polygon(LAUNCH_ACTOR), 3, 2))
        base = natives[background]
        native = Image.composite(plate, base, matte)
        if name == "B_ko_sliding":
            # Keep the exact undeformed dizzy hamster + spinning stars from
            # A_ko_dizzy sliding smoothly down-left behind the unheld C++ book
            # over the clean wall and B_ko_sliding's rear hamster + empty chair.
            wall_top = ImageChops.darker(matte, feather(polygon(SLIDING_WALL_TOP), 3, 2))
            wall_bot = ImageChops.darker(matte, feather(polygon(SLIDING_WALL_BOT), 3, 2))
            native = Image.composite(natives["A_ko_fall_out"], native, wall_top)
            native = Image.composite(natives["A_step_takeover"], native, wall_bot)
            dx, dy = -12, 16
            p41 = natives["A_ko_dizzy"]
            shifted_ham = Image.new("RGB", SIZE)
            shifted_ham.paste(p41, (dx, dy))
            ham_mask = Image.new("L", SIZE)
            ham_mask.paste(feather(polygon(SLIDING_READER), 3, 1.5), (dx, dy))
            ham_mask = ImageChops.darker(matte, ham_mask)
            native = Image.composite(shifted_ham, native, ham_mask)
            star_diff = ImageChops.difference(p41, natives["A_ko_fall_out"]).convert("L")
            star_matte = Image.new("L", SIZE)
            for sy in range(126, 175):
                for sx in range(74, 178):
                    val = star_diff.getpixel((sx, sy))
                    if val > 22:
                        star_matte.putpixel((sx, sy), min(255, int((val - 22) * 5)))
            star_matte = star_matte.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
            shifted_stars = Image.new("L", SIZE)
            shifted_stars.paste(star_matte, (dx, dy))
            shifted_stars = ImageChops.darker(matte, shifted_stars)
            native = Image.composite(shifted_ham, native, shifted_stars)
        if name in {"B_ko_sliding", "B_hop_launch", "B_hop_land"}:
            book_mask = unheld_book_mask
            if name == "B_hop_land":
                desk_edge = ImageChops.darker(editable, feather(polygon(LANDING_DESK_EDGE), 3, 2))
                book_mask = ImageChops.lighter(book_mask, desk_edge)
                for tip in LANDING_PAW_TIPS:
                    book_mask = ImageChops.subtract(book_mask, feather(polygon(tip), 3, 1))
            native = Image.composite(natives["A_step_takeover"], native, book_mask)
            matte = ImageChops.lighter(matte, book_mask)
        assert_fixed(base, native, fixed_pixels(matte))
        natives[name] = native
        frame = finish_pose(p0, base_display, native, editable, holdouts)
        if name in {"B_hop_launch", "B_hop_land"}:
            fixed_display = display(fixed_pixels(matte), Image.Resampling.NEAREST)
            frame = Image.composite(rendered[background], frame, fixed_display)
            assert_fixed(rendered[background], frame, fixed_display)
            assert_fixed(base_display, frame, display(holdouts, Image.Resampling.NEAREST))
        rendered[name] = frame

    # Keep the wall outside the crossing and new hop silhouettes on the
    # same restored plate in all three frames.
    for name, matte in (
        ("B_hop_launch", pose_mask(LAUNCH)[0]),
        ("A_step_takeover", crossing_mask),
        ("B_hop_land", pose_mask(LANDING)[0]),
    ):
        wall = ImageChops.subtract(fixed_pixels(matte), polygon(UNHELD_BOOK))
        if name == "B_hop_land":
            wall = ImageChops.subtract(wall, polygon(LANDING_DESK_EDGE))
        assert_fixed(natives["E_duck_gone"], natives[name], wall)
        # Exclude the three-pixel neighborhood sampled by Lanczos.
        display_wall = display(wall.filter(ImageFilter.MinFilter(7)), Image.Resampling.NEAREST)
        assert_fixed(rendered["E_duck_gone"], rendered[name], display_wall)
    return natives, rendered


def main():
    natives, rendered = compose()
    frames = []
    for (start, name), (end, _) in zip(TRACK, (*TRACK[1:], (COUNT, None))):
        frames.extend([rendered[name]] * (end - start))
    assert len(frames) == COUNT
    assert len(MOMENTS) == 12
    assert frames[23].tobytes() == display(natives["P0"]).tobytes()
    assert frames[0] is rendered["A_sneak"]
    assert frames[-1] is rendered["E_seated_proud"]

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, name in (*MOMENTS, (203, "E_seated_proud")):
        natives[name].save(native_dir / f"{index:03}-{name}.png", optimize=True)

    export(frames)
    verify_apng(frames)
    verify_mp4()
    sheet(ROOT / "key-moments.jpg", [
        (f"093-128, 137-203 | {name}" if index == 93 else
         f"{index:03} | {index / FPS:.2f} s | {name}", rendered[name])
        for index, name in MOMENTS
    ], columns=4)
    print(f"{COUNT} decoded frames match the render, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
