"""Composite the Act 5 character and painted foreground cues for review."""

from pathlib import Path
import runpy
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT.parent / "phase5.3"
BASELINE = ROOT.parent / "phase5.4"
PHASE_53 = runpy.run_path(str(PREVIOUS / "build.py"))
PHASE_52 = PHASE_53["PHASE_52"]
TRACK = PHASE_53["TRACK"]
load_rgb = PHASE_53["load_rgb"]
assert_fixed = PHASE_53["assert_fixed"]
display = PHASE_53["display"]
render_tracks = PHASE_53["render_tracks"]
SIZE, DISPLAY, FPS, COUNT = (PHASE_53[key] for key in ("SIZE", "DISPLAY", "FPS", "COUNT"))

READING_POSES = ("read_in", "read_down", "read_down_shift")
# Keep the cap, ears and outer cheek contours from the corresponding 5.4 cel.
FACE_AND_PAW = (
    (412, 418), (447, 370), (522, 365), (614, 359), (663, 398),
    (694, 451), (692, 506), (666, 535), (618, 556), (542, 585),
    (478, 561), (423, 545), (398, 508), (395, 460),
)

CUE_CENTER = (345, 222)
CUE_CLEARANCE = (278, 170, 425, 292)
# Board-side contour of the nearest painted cap and ear across the cue poses.
# This includes a narrow margin over their outlines, separate from the wider
# character matte that also carries some chalkboard texture.
CAP_AND_EAR = (
    (425, 213), (412, 229), (397, 244), (382, 256), (374, 260),
    (367, 260), (363, 264), (353, 265), (341, 266), (327, 267),
    (318, 271), (306, 277), (295, 283), (278, 292), (425, 292),
)

# Windows around the body and six painted rays in the 1312 × 1199 pop donor.
BULB_BODY = ((386, 250), (890, 250), (890, 390), (964, 547),
             (966, 682), (881, 797), (876, 821), (823, 872),
             (770, 1128), (495, 1128), (466, 885), (393, 802),
             (314, 702), (307, 547), (361, 401), (394, 373))
POP_RAYS = (
    (225, 202, 395, 378), (902, 202, 1070, 378),
    (110, 563, 300, 642), (971, 563, 1178, 642),
    (238, 797, 393, 954), (876, 798, 1035, 954),
)
GLOW_RAYS = (
    (205, 105, 409, 331), (892, 105, 1109, 331),
    (46, 549, 321, 624), (956, 549, 1266, 624),
    (204, 773, 416, 989), (869, 773, 1069, 989),
)


def donor(name):
    with Image.open(ROOT / "source" / f"{name}.png") as original:
        paint = original.convert("RGBA")
    # Extract the solid pencil silhouette from ImageGen's translucent aura.
    paint.putalpha(paint.getchannel("A").point(
        lambda value: round(255 * max(0, min(1, (value - 228) / 21)))))
    return paint


def pigment_bounds(paint):
    return paint.getchannel("A").point(lambda value: 255 if value >= 128 else 0).getbbox()


def fit_pigment(paint, height, width=None):
    left, top, right, bottom = pigment_bounds(paint)
    if width is None:
        width = round((right - left) * height / (bottom - top))
    return paint.resize((width, height), Image.Resampling.LANCZOS,
                        box=(left, top, right, bottom))


def question(name, split_y, height, dot_height, gap, tilt=0):
    paint = donor(name)
    hook = fit_pigment(paint.crop((0, 0, paint.width, split_y)), height - dot_height - gap)
    dot = fit_pigment(paint.crop((0, split_y, paint.width, paint.height)), dot_height)
    mark = Image.new("RGBA", (hook.width, height))
    mark.alpha_composite(hook)
    mark.alpha_composite(dot, ((hook.width - dot.width) // 2, height - dot_height))
    if tilt:
        mark = mark.rotate(tilt, Image.Resampling.BICUBIC, expand=True)
        mark = fit_pigment(mark, height)
    canvas = Image.new("RGBA", SIZE)
    canvas.alpha_composite(mark, (CUE_CENTER[0] - mark.width // 2, CUE_CENTER[1] - mark.height // 2))
    return canvas


def bulb_body(paint):
    region = Image.new("L", paint.size)
    ImageDraw.Draw(region).polygon(BULB_BODY, fill=255)
    body = paint.copy()
    body.putalpha(ImageChops.multiply(paint.getchannel("A"), region))
    return fit_pigment(body, 81, 61)


def bulb_cel(body, rays, windows, glow):
    mark = Image.new("RGBA", SIZE)
    mark.alpha_composite(body, (314, 185))
    # The lower-left ray sits inside the available board space, beside the dot
    # of the equation. The three rays on the right follow the cap's slope.
    positions = ((306, 177, 13, 15), (373, 177, 13, 15),
                 (289, 204, 17, 5), (383, 204, 17, 5),
                 (321, 243, 13, 13), (371, 240, 13, 13))
    for index, ((left, top, width, height), window) in enumerate(zip(positions, windows, strict=True)):
        if glow:
            left += (-2, -2, -2, -2, 1, -4)[index]
            top -= 1
            width += 4
            height += 3
        ray = fit_pigment(rays.crop(window), height, width)
        mark.alpha_composite(ray, (left, top))
    return mark


def foreground_cels(allowed):
    pop = donor("cue_bulb_pop")
    body = bulb_body(pop)
    art = {
        "cue_q_in": (question("cue_q_in", 919, 56, 15, 3, tilt=8), 35, 4),
        "cue_q": (question("cue_q", 1020, 88, 23, 5), 42, 5),
        "cue_bulb_pop": (bulb_cel(body, pop, POP_RAYS, False), 53, 5),
        "cue_bulb_glow": (bulb_cel(body, donor("cue_bulb_glow"), GLOW_RAYS, True), 74, 7),
    }
    cues = {}
    halo_clearance = allowed.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(2))
    for name, (mark, warmth, falloff) in art.items():
        pigment = mark.getchannel("A")
        solid = pigment.point(lambda value: 255 if value >= 128 else 0)
        assert not ImageChops.subtract(solid, allowed).getbbox(), name
        halo = pigment.filter(ImageFilter.GaussianBlur(falloff)).point(
            lambda value: round(value * warmth / 255))
        glow = Image.new("RGBA", SIZE, (242, 175, 68))
        glow.putalpha(ImageChops.multiply(halo, halo_clearance))
        glow = Image.alpha_composite(glow, mark)
        matte = ImageChops.multiply(glow.getchannel("A"), allowed)
        bbox = solid.getbbox()
        shown = display(pigment).point(lambda value: 255 if value >= 128 else 0).getbbox()
        print(f"{name}: pigment {bbox}, height {bbox[3] - bbox[1]} native / {shown[3] - shown[1]} display")
        cues[name] = (glow.convert("RGB"), matte)
    return cues


def align_page_scan(plate):
    """Reduce the measured 9–12 px drift to a 2–3 px scan."""
    columns = ((388, 0), (460, 9), (506, 9), (539, 7), (581, 7),
               (600, 9), (656, 9), (706, 0))
    rows = ((380, 0), (415, 1), (573, 1), (602, 0))
    mesh = []
    for (left, left_dx), (right, right_dx) in zip(columns, columns[1:]):
        for (top, top_dy), (bottom, bottom_dy) in zip(rows, rows[1:]):
            # Sample from the right and one row up where the donor has drifted.
            mesh.append(((left, top, right, bottom), (
                left + left_dx, top - top_dy, left + left_dx, bottom - bottom_dy,
                right + right_dx, bottom - bottom_dy, right + right_dx, top - top_dy,
            )))
    region = (columns[0][0], rows[0][0], columns[-1][0], rows[-1][0])
    aligned = plate.transform(SIZE, Image.Transform.MESH, mesh, Image.Resampling.BICUBIC)
    plate = plate.copy()
    plate.paste(aligned.crop(region), region)
    return plate


def character_frames(p0, mask, protected):
    frames = {"original": p0}
    face_matte = PHASE_52["polygon"](FACE_AND_PAW).filter(ImageFilter.GaussianBlur(5))
    for pose in dict.fromkeys(pose for _, pose, _, _ in TRACK[1:]):
        donor_path = ROOT / "source" / f"{pose}.png"
        baseline_path = BASELINE / "source" / donor_path.name
        if pose not in READING_POSES:
            assert donor_path.read_bytes() == baseline_path.read_bytes()
        plate, registration = PHASE_52["register"](p0, load_rgb(donor_path))
        if pose == "read_down_shift":
            plate = Image.composite(align_page_scan(plate), reading_plate, face_matte)
        elif pose in READING_POSES:
            baseline_plate, _ = PHASE_52["register"](p0, load_rgb(baseline_path))
            plate = Image.composite(plate, baseline_plate, face_matte)
            if pose == "read_down":
                reading_plate = plate
        frame = Image.composite(plate, p0, mask)
        assert_fixed(p0, frame, protected)
        print(f"{pose}: {registration}")
        frames[pose] = frame
    return frames


def preserve_cap_and_ear(p0, characters, character_matte, holdout, frames, moments):
    """Keep resampling from spilling cue pigment onto the painted outlines."""
    nearest = Image.Resampling.NEAREST
    holdout_display = display(holdout, nearest)
    fixed_display = display(character_matte.point(lambda value: 0 if value else 255), nearest)
    base_display = display(p0)
    ends = [entry[0] for entry in TRACK[1:]] + [COUNT]
    for (start, pose, cue, _), end in zip(TRACK, ends, strict=True):
        if cue is None:
            continue
        character = characters[pose]
        assert_fixed(character, moments[start][1], holdout)
        clean = Image.composite(base_display, display(character), fixed_display)
        for index in range(start, end):
            frames[index] = Image.composite(clean, frames[index], holdout_display)
            assert_fixed(clean, frames[index], holdout_display)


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
    path = ROOT / "loop.png"
    payload = path.read_bytes()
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
    with Image.open(path) as apng:
        assert (apng.size, apng.n_frames, apng.info["loop"]) == (DISPLAY, COUNT, 0)
        for index, expected in enumerate(frames):
            apng.seek(index)
            assert apng.convert("RGB").tobytes() == expected.tobytes(), index


def main():
    p0 = load_rgb(PHASE_52["STORYBOARD"]).crop(PHASE_52["CROP"])
    character_matte, protected = PHASE_52["pose_masks"]()
    characters = character_frames(p0, character_matte, protected)
    clearance = Image.new("L", SIZE)
    left, top, right, bottom = CUE_CLEARANCE
    ImageDraw.Draw(clearance).rectangle((left, top, right - 1, bottom - 1), fill=255)
    scene_holdouts = ImageChops.subtract(protected, clearance)
    for contour in (PHASE_53["TITLE_AND_CLOUD"], PHASE_53["LEFT_FORMULA"]):
        scene_holdouts = ImageChops.lighter(scene_holdouts, PHASE_52["polygon"](contour))
    # Preserve the painted character; some of the character track's matte is
    # chalkboard margin and can naturally sit behind the floating cue.
    cap_and_ear = PHASE_52["polygon"](CAP_AND_EAR)
    cue_holdout = ImageChops.lighter(scene_holdouts, cap_and_ear)
    allowed = ImageChops.multiply(clearance, ImageChops.invert(cue_holdout))
    cues = foreground_cels(allowed)
    frames, moments = render_tracks(p0, characters, character_matte, cues, scene_holdouts)
    preserve_cap_and_ear(p0, characters, character_matte, cap_and_ear, frames, moments)

    native_dir = ROOT / "keyframes"
    native_dir.mkdir(exist_ok=True)
    for index, (name, native) in moments.items():
        native.save(native_dir / f"{index:03}-{name}.png", optimize=True)
    export(frames)
    verify_apng(frames)
    PHASE_52["sheet"](ROOT / "key-moments.jpg", [
        (f"{index:03} | {index / FPS:.2f} s | {name}", frames[index])
        for index, (name, _) in moments.items()
    ])
    print(f"{COUNT} decoded APNG frames match the render, 1/{FPS} s each, loop=0.")


if __name__ == "__main__":
    main()
