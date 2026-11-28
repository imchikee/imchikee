"""Register the painted Act 6 poses and export the lossless review loop."""

from pathlib import Path
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
STORYBOARD = ROOT / "../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png"
CROP = (965, 3, 1858, 842)
SIZE = (893, 839)
DISPLAY = (534, 485)
FPS = 30
COUNT = 135

REFERENCE = (218, 178, 787, 695)
# Static edges distributed across the edit crop: books, wall, scope and glassware.
ANCHORS = ((225, 226, 274, 377), (342, 183, 405, 248),
           (674, 205, 781, 365), (637, 491, 712, 578),
           (714, 579, 779, 647), (309, 650, 424, 689))

# Native coordinates for the moving face, cap brim, cheeks and forepaw.
# The cap crown, ear rims and lower torso stay anchored to the original.
HAMSTER = [
    (268, 471), (271, 444), (280, 416), (290, 403), (311, 392),
    (333, 393), (354, 382), (378, 367), (397, 341), (405, 322),
    (413, 304), (447, 293), (485, 278), (522, 274), (560, 271),
    (592, 280), (609, 294), (613, 317), (606, 338), (628, 354),
    (650, 351), (667, 355), (676, 370), (684, 383), (704, 399),
    (720, 422), (731, 447), (737, 481), (731, 517), (716, 545),
    (700, 562), (674, 572), (635, 612), (552, 639), (504, 637),
    (482, 611), (446, 601), (399, 612), (357, 616), (286, 603),
    (284, 586), (280, 537), (271, 520),
]

# The observed edges of the opaque foreground overlapping the actor. The
# thin far-lens rim above the eyepiece belongs to the actor, not the scope.
MICROSCOPE = [
    (514, 675), (551, 669), (548, 662), (542, 645), (540, 633),
    (541, 619), (545, 614), (554, 611), (560, 605), (561, 597),
    (567, 593), (568, 586), (565, 579), (568, 573), (568, 569),
    (565, 565), (561, 561), (555, 557), (551, 555),
    (553, 541), (561, 527), (570, 516), (583, 507), (587, 499),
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
# Keep the original scope contact during discovery, including the soft paw edge.
DISCOVERY_CONTACT = [(485, 559), (506, 544), (572, 544), (584, 626),
                     (512, 633), (482, 622)]

TRACK = ((0, "original"), (14, "focus_in"), (18, "focus"),
         (44, "focus_in"), (48, "original"), (52, "lift_in"),
         (56, "eureka"), (82, "eureka_smile"), (89, "eureka"),
         (102, "lift_in"), (107, "original"))
MOMENTS = {0: "original", 14: "focus_in", 18: "focus", 52: "lift_in",
           56: "eureka", 82: "eureka_smile", 134: "settle"}


def load_rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def polygon(points):
    matte = Image.new("L", SIZE)
    ImageDraw.Draw(matte).polygon(points, fill=255)
    return matte


def pose_masks():
    silhouette = polygon(HAMSTER)
    # Lock the background (including title, wall and tabletop) and hard
    # foreground occlusions. Feather only inward, in the spatial mask.
    locked = ImageChops.invert(silhouette.filter(ImageFilter.MinFilter(5)))
    foreground = Image.new("L", SIZE)
    for contour in (MICROSCOPE, LEFT_STACK, TUBES_AND_RACK, CANDLE,
                    RIGHT_GLASS, CULTURE_DISH):
        foreground = ImageChops.lighter(foreground, polygon(contour))
    protected = ImageChops.lighter(locked, foreground)
    inset = silhouette.filter(ImageFilter.MinFilter(7))
    soft_edge = inset.filter(ImageFilter.GaussianBlur(3))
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
    mask, protected = pose_masks()
    base_display = display(p0)
    protected_display = display(protected, Image.Resampling.NEAREST)
    contact_fade = ImageChops.invert(
        polygon(DISCOVERY_CONTACT).filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(3))
    )
    natives = {"original": p0, "settle": p0}
    rendered = {"original": base_display, "settle": base_display}
    for name in MOMENTS.values():
        if name in natives:
            continue
        donor = load_rgb(ROOT / "source" / f"{name}.png")
        plate, registration = register(p0, donor)
        print(f"{name}: scale percent delta, x, y = {registration}")
        pose_mask = mask
        if name in ("eureka", "eureka_smile"):
            pose_mask = ImageChops.multiply(mask, contact_fade)
        fixed = pose_mask.point(lambda value: 0 if value else 255)
        fixed_display = display(fixed, Image.Resampling.NEAREST)
        native = Image.composite(plate, p0, pose_mask)
        assert_fixed(p0, native, fixed)
        assert_fixed(p0, native, protected)
        # Restore the fixed display pixels after the Lanczos sampling footprint.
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
    sheet(ROOT / "key-moments.jpg", [(f"{index:03} | {index / FPS:.2f} s | {name}", rendered[name])
                                    for index, name in MOMENTS.items()])
    print("135 decoded frames match the render, 1/30 s each, loop=0.")


if __name__ == "__main__":
    main()
