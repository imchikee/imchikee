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

# Native spatial mattes. Original artwork and the
# ImageGen donors supply every scene pixel, including all light and texture.
APERTURE = [(226, 177), (232, 155), (239, 140), (247, 127), (258, 118),
            (270, 112), (284, 108), (298, 108), (308, 110), (318, 120),
            (327, 137), (332, 154), (338, 172), (341, 195), (341, 222),
            (339, 240), (328, 245), (324, 259), (284, 259), (274, 275),
            (267, 296), (260, 322), (255, 329), (246, 324), (234, 313),
            (224, 297), (217, 273), (213, 247), (213, 225), (217, 199)]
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
         (91, 271), (93, 292), (92, 320), (91, 327), (104, 327),
         (106, 332), (111, 337), (115, 345), (115, 350), (111, 355), (76, 348),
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
               (48, "H_step_mid"), (56, "H_crouch"), (78, "H_leap"),
               (87, "H_enter"), (96, "H_vanish"), (103, None))
PORTAL_PHASES = ("H_empty", "V_empty_1", "V_empty_2")
FLOOR_TUBES = {"V_empty_1": "V_swirl_1", "V_empty_2": "V_swirl_2"}
SOURCE_NAMES = ("H_pull_mid", "H_pull_down", "H_step_mid", "V_swirl_1", "V_swirl_2",
                "H_empty", "V_empty_1", "V_empty_2", "V_empty_flash",
                "H_crouch", "H_leap", "H_enter", "H_vanish")
MOMENTS = {0: "original", 14: "H_pull_mid", 18: "H_pull_down", 48: "H_step_mid",
           56: "H_crouch", 78: "H_leap", 87: "H_enter", 96: "H_vanish",
           103: "V_empty_flash", 112: "H_empty", 116: "V_empty_1", 149: "H_empty"}

# These native contours describe where the painted layers may overwrite P0.
TITLE = [(0, 0), (337, 0), (337, 63), (0, 71)]
EMPTY_REVEAL = [(91, 362), (86, 346), (96, 306), (90, 270), (113, 245),
                (117, 220), (125, 201), (139, 192), (155, 184), (171, 173),
                (192, 171), (230, 171), (247, 173), (263, 197), (271, 215),
                (288, 219), (320, 218), (330, 250), (284, 271), (269, 354),
                (245, 373), (84, 373)]
LEVER_DOWN = [(285, 260), (294, 253), (298, 245), (298, 229), (307, 224),
              (317, 224), (325, 229), (327, 239), (323, 249), (313, 254),
              (311, 261)]
# Exposed knob and shaft in the verified pose. H_empty supplies the parts
# that were hidden by the gripping paw.
LEVER_KNOB = [(301, 233), (305, 229), (310, 226), (317, 227), (322, 231),
                (324, 237), (322, 244), (317, 248), (311, 250), (308, 247),
              (309, 242), (306, 237)]
LEVER_SHAFT = [(293, 258), (299, 253), (304, 248), (307, 249), (304, 254),
               (300, 259)]

# Individual silhouettes are traced against each registered painting.
AIRBORNE = {
    "H_leap": [(177, 172), (180, 164), (190, 158), (199, 158), (202, 161),
               (209, 155), (219, 146), (229, 145), (237, 148), (243, 144),
               (254, 146), (263, 151), (267, 159), (262, 165), (272, 173),
               (276, 179), (280, 184), (281, 195), (278, 204), (284, 199),
               (289, 193), (296, 193), (298, 200), (295, 205), (287, 209),
               (277, 220), (265, 229), (255, 235), (252, 244), (246, 253),
               (237, 263), (229, 267), (212, 272), (200, 279), (180, 281),
               (170, 287), (163, 290), (157, 287), (157, 281), (164, 273),
               (159, 273), (153, 281), (147, 282), (145, 277), (149, 271),
               (154, 265), (151, 259), (150, 247), (154, 237), (160, 232),
               (156, 222), (157, 216), (170, 203), (172, 198), (183, 193),
               (191, 192), (190, 186), (181, 185)],
    "H_enter": [(249, 154), (254, 151), (261, 148), (265, 150), (270, 143),
                (279, 140), (284, 140), (287, 142), (291, 138), (299, 138),
                (305, 142), (308, 148), (308, 152), (314, 159), (317, 165),
                (317, 172), (316, 173), (321, 169), (325, 170), (327, 174),
                (325, 178), (320, 182), (314, 187), (307, 193), (294, 199),
                (291, 207), (284, 214), (270, 220), (251, 223), (246, 227),
                (240, 230), (236, 226), (235, 223), (230, 225), (229, 219),
                (234, 213), (236, 210), (233, 204), (233, 199), (236, 194),
                (240, 191), (238, 184), (239, 180), (246, 174), (248, 170),
                (256, 169), (253, 165), (249, 163)],
    "H_vanish": [(272, 164), (281, 161), (285, 157), (294, 158), (298, 154),
                 (306, 157), (311, 162), (312, 166), (318, 174), (319, 179),
                 (324, 177), (327, 181), (325, 185), (319, 189), (309, 195),
                 (298, 200), (291, 209), (282, 213), (273, 219), (265, 221),
                 (263, 217), (259, 216), (259, 212), (265, 206), (264, 198),
                 (265, 190), (268, 184), (275, 179), (273, 175)],
}
FLOOR_OCCLUSION = {
    "H_pull_mid": [(130, 181), (238, 177), (249, 188), (250, 209), (262, 220),
                   (269, 244), (280, 238), (287, 232), (299, 226), (314, 230),
                   (315, 244), (297, 259), (275, 281), (254, 290), (251, 336),
                   (109, 368), (104, 240)],
    "H_pull_down": [(130, 178), (240, 179), (252, 190), (255, 209), (268, 224),
                    (273, 248), (290, 237), (304, 226), (320, 225), (325, 236),
                    (321, 248), (303, 258), (279, 278), (252, 292), (248, 336),
                    (109, 368), (102, 240)],
    "H_step_mid": [(130, 179), (239, 180), (252, 191), (255, 208), (262, 224),
                   (262, 253), (251, 272), (249, 299), (244, 340), (100, 366),
                   (101, 241)],
    "H_crouch": [(129, 185), (223, 185), (240, 186), (251, 193), (257, 208),
                 (268, 225), (273, 244), (270, 259), (255, 270), (255, 288),
                 (242, 299), (241, 341), (105, 368), (102, 241)],
}


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    """Rasterize a spatial matte with a scanline fill at native resolution."""
    width, height = SIZE
    pixels = bytearray(width * height)
    edges = tuple(zip(points, (*points[1:], points[0])))
    for y in range(height):
        scan = y + 0.5
        crossings = sorted(x0 + (scan - y0) * (x1 - x0) / (y1 - y0)
                           for (x0, y0), (x1, y1) in edges
                           if min(y0, y1) <= scan < max(y0, y1))
        for left, right in zip(crossings[::2], crossings[1::2]):
            first = max(0, round(left))
            last = min(width, round(right))
            pixels[y * width + first:y * width + last] = b"\xff" * (last - first)
    return Image.frombytes("L", SIZE, bytes(pixels))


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


def support(matte):
    return matte.point(lambda value: 255 if value else 0)


def verify_fixed(reference, frame, fixed):
    assert not ImageChops.multiply(ImageChops.difference(reference, frame),
                                   fixed.convert("RGB")).getbbox()


def portal_phase(index):
    if index < 14:
        return None
    if index < 22:
        turn = (index - 14) // 6
    elif index < 103:
        turn = 1 + (index - 22) // 4
    elif index < 112:
        return "V_empty_flash"
    else:
        turn = (index - 112) // 4
    return PORTAL_PHASES[turn % len(PORTAL_PHASES)]


def main():
    p0 = load_rgb(STORYBOARD).crop(CROP)
    paintings = {}
    for name in SOURCE_NAMES:
        paintings[name], fit = register(p0, load_rgb(ROOT / "source" / f"{name}.png"))
        print(f"{name}: scale delta (%), dx, dy = {fit}", flush=True)

    foreground = union(map(polygon, (TITLE, PROPS, CONSOLE, ARCH)))
    lever = ImageChops.subtract(polygon(LEVER_DOWN), foreground)
    lever_anchor = union(map(polygon, (LEVER_KNOB, LEVER_SHAFT)))
    anchor_display = display(lever_anchor, Image.Resampling.NEAREST)
    lever_display = display(lever, Image.Resampling.NEAREST)
    reveal = ImageChops.subtract(inset_feather(polygon(EMPTY_REVEAL), 3, 1.2), foreground)
    floor_actor = ImageChops.subtract(inset_feather(polygon(ACTOR), 3, 1.2), foreground)
    portal = ImageChops.subtract(inset_feather(polygon(APERTURE), 3, 1.2), foreground)
    tubes = union(inset_feather(polygon(points), 3, 1.3) for points in TUBES)
    # The flying actor can pass in front of the arch. The book stack, lab glass
    # and console stay in the foreground even during the jump.
    front_props = union(map(polygon, (TITLE, PROPS, CONSOLE)))
    airborne = {
        name: ImageChops.subtract(
            inset_feather(polygon(points), 3, 1.8 if name == "H_vanish" else 0.9), front_props)
        for name, points in AIRBORNE.items()
    }
    blank = Image.new("L", SIZE)
    floor_occlusion = {name: polygon(points) for name, points in FLOOR_OCCLUSION.items()}

    empty = p0.copy()
    empty.paste(paintings["H_empty"], (0, 0), reveal)
    empty.paste(paintings["H_empty"], (0, 0), portal)
    empty.paste(paintings["H_empty"], (0, 0), lever)
    empty.paste(paintings["H_pull_down"], (0, 0), lever_anchor)
    render_base = display(p0)
    empty_support = support(union([reveal, portal, lever]))
    empty_fixed_display = display(ImageChops.invert(empty_support), Image.Resampling.NEAREST)
    render_empty = Image.composite(render_base, display(empty), empty_fixed_display)
    protected = ImageChops.invert(support(union([reveal, floor_actor, portal, tubes, lever,
                                                *airborne.values()])))
    display_protected = display(protected, Image.Resampling.NEAREST)
    fixed_background = ImageChops.invert(support(union([portal, tubes, *airborne.values()])))
    display_fixed_background = display(fixed_background, Image.Resampling.NEAREST)

    @lru_cache(maxsize=None)
    def compose(pose, phase, stage):
        if stage == "opening":
            return p0, render_base

        flight = stage == "flight"
        base, rendered_base = (empty, render_empty) if flight else (p0, render_base)
        native = base.copy()
        if flight:
            actor = airborne.get(pose, blank)
            portal_matte = ImageChops.subtract(portal, lever)
        else:
            actor = floor_actor
            native.paste(paintings[pose], (0, 0), actor)
            portal_matte = ImageChops.subtract(portal, union([floor_occlusion[pose], lever]))
        native.paste(paintings[phase], (0, 0), portal_matte)
        tube_phase = phase if flight else FLOOR_TUBES.get(phase, phase)
        native.paste(paintings[tube_phase], (0, 0), tubes)
        if flight and pose:
            native.paste(paintings[pose], (0, 0), actor)
        if stage != "pull-mid":
            # The pulling paw already occludes part of the shaft in this plate.
            native.paste(empty, (0, 0), lever_anchor if pose == "H_pull_down" else lever)

        active = support(union([actor, portal_matte, tubes, lever]))
        fixed = ImageChops.invert(active)
        display_fixed = display(fixed, Image.Resampling.NEAREST)
        rendered = Image.composite(rendered_base, display(native), display_fixed)
        if stage != "pull-mid":
            # Keep the visible knob and, after release, the newly exposed shaft.
            rendered.paste(render_empty, (0, 0),
                           anchor_display if pose == "H_pull_down" else lever_display)
        verify_fixed(base, native, fixed)
        verify_fixed(rendered_base, rendered, display_fixed)
        return native, rendered

    natives = []
    frames = []
    for index in range(COUNT):
        pose = next(name for start, name in reversed(ACTOR_TRACK) if start <= index)
        stage = ("opening" if index < 14 else "pull-mid" if index < 18 else
                 "floor" if index < 78 else "flight")
        native, frame = compose(pose, portal_phase(index), stage)
        verify_fixed(p0, native, protected)
        verify_fixed(render_base, frame, display_protected)
        if index >= 18:
            verify_fixed(paintings["H_pull_down"], native, lever_anchor)
            verify_fixed(render_empty, frame, anchor_display)
        if index >= 48:
            verify_fixed(empty, native, lever)
            verify_fixed(render_empty, frame, lever_display)
        if index >= 78:
            verify_fixed(empty, native, fixed_background)
            verify_fixed(render_empty, frame, display_fixed_background)
        natives.append(native)
        frames.append(frame)
    assert natives[0].tobytes() == p0.tobytes()
    assert frames[0].tobytes() == render_base.tobytes()

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    panels = []
    for index, name in MOMENTS.items():
        natives[index].save(native_dir / f"{index:03}-{name}.png", optimize=True)
        panels.append((f"{index:03} | {index / FPS:.2f} s | {name}", frames[index]))
    export(frames)
    verify_apng(frames)
    sheet(ROOT / "key-moments.jpg", panels, columns=3)
    print("150 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
