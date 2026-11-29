"""Composite the Act 5 character and chalkboard tracks and export the review media."""

from pathlib import Path
import runpy
import struct
import subprocess

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parent
PHASE_52 = runpy.run_path(str(ROOT.parent / "phase5.2" / "build.py"))
load_rgb = PHASE_52["load_rgb"]
display = PHASE_52["display"]
assert_fixed = PHASE_52["assert_fixed"]

SIZE, DISPLAY, FPS, COUNT = (PHASE_52[key] for key in ("SIZE", "DISPLAY", "FPS", "COUNT"))

# Frame, character, cue, and cue opacity. Every character pose is a complete cel.
TRACK = (
    (0, "original", None, 0),
    (10, "look_up_in", "cue_q_in", (0.60, 0.80, 1.0)),
    (13, "look_up", "cue_q", 1),
    (26, "look_up_breathe", "cue_q", 1),
    (39, "look_up", "cue_q", 1),
    (45, "look_up_in", "cue_q_in", (1.0, 0.85, 0.70, 0.50)),
    (49, "aha_in", "cue_bulb_pop", 1),
    (54, "aha", "cue_bulb_glow", 1),
    (62, "aha", "cue_bulb_pop", 1),
    (69, "nod_in", "cue_bulb_pop", (0.82, 0.56, 0.29)),
    (72, "smile_nod", None, 0),
    (80, "nod_to_read", None, 0),
    (84, "read_in", None, 0),
    (88, "read_down", None, 0),
    (105, "read_down_shift", None, 0),
    (122, "read_down", None, 0),
)



# Native P0 crop used for ImageGen. The title edge, equation, cap and ear
# bracket the crop and provide scale/position references.
CUE_REFERENCE = (193, 92, 519, 358)
CUE_CLEARANCE = (303, 177, 363, 232)
CUE_CENTER = (331, 208)
TITLE_AND_CLOUD = ((0, 0), (933, 0), (933, 174), (0, 174))
LEFT_FORMULA = ((0, 170), (285, 170), (285, 211), (310, 217),
                (318, 233), (320, 255), (285, 265), (272, 284), (0, 284))

# Pigment windows in each donor after scaling to the reference crop.
QUESTION = (145, 126, 168, 168)
QUESTION_FAINT = (144, 130, 166, 168)
BULB_BODY = (143, 130, 168, 169)
POP_RAYS = (
    (130, 132, 144, 140), (141, 119, 151, 131), (167, 121, 179, 133),
    (173, 142, 185, 149), (131, 149, 144, 158),
)
GLOW_RAYS = (
    (128, 130, 144, 140), (139, 117, 152, 132), (167, 119, 181, 133),
    (173, 142, 187, 150), (129, 149, 144, 160),
)


def chalk_donor(name):
    donor = load_rgb(ROOT / "source" / f"{name}.png")
    left, top, right, bottom = CUE_REFERENCE
    return donor.resize((right - left, bottom - top), Image.Resampling.LANCZOS)


def stamp(ink, matte, donor, window, offset, *, outline=False):
    """Transfer colored pencil and chalk pigment without the donor's board."""
    patch = donor.crop(window)
    alpha = Image.new("L", patch.size)
    coverage = []
    red_channel, _, blue_channel = patch.split()
    for red, blue in zip(red_channel.tobytes(), blue_channel.tobytes()):
        intensity = (red - 80) / 52
        if outline:
            # Warm brown outline and screw threads are darker than chalk.
            intensity = max(intensity, (red - blue - 16) / 30)
        coverage.append(round(255 * max(0, min(1, intensity))))
    alpha.putdata(coverage)
    origin = (window[0] + offset[0], window[1] + offset[1])
    ink.paste(patch, origin)
    matte.paste(alpha, origin)


def chalk_frames(p0, character_matte, clearance):
    cues = {}
    pop = chalk_donor("cue_bulb_pop")
    pop_offset = (CUE_CENTER[0] - 155, CUE_CENTER[1] - 149)
    for cue in dict.fromkeys(cue for _, _, cue, _ in TRACK if cue):
        ink, matte = p0.copy(), Image.new("L", SIZE)
        if cue in ("cue_q_in", "cue_q"):
            window = QUESTION_FAINT if cue == "cue_q_in" else QUESTION
            offset = (CUE_CENTER[0] - 155, CUE_CENTER[1] - 147)
            stamp(ink, matte, chalk_donor(cue), window, offset)
        else:
            if cue == "cue_bulb_pop":
                for window in POP_RAYS:
                    stamp(ink, matte, pop, window, pop_offset)
            else:
                glow = chalk_donor(cue)
                for window in GLOW_RAYS:
                    stamp(ink, matte, glow, window, pop_offset)
            # The envelope, outline, filament and screw base stay pixel-locked.
            stamp(ink, matte, pop, BULB_BODY, pop_offset, outline=True)

        assert matte.getbbox() and not ImageChops.subtract(matte, clearance).getbbox(), cue
        assert not ImageChops.darker(matte, character_matte).getbbox(), cue
        print(f"{cue}: native pigment bounds {matte.getbbox()}")
        cues[cue] = (ink, matte)
    return cues


def character_frames(p0, mask, protected):
    frames = {"original": p0}
    for pose in dict.fromkeys(pose for _, pose, _, _ in TRACK[1:]):
        donor_path = ROOT / "source" / f"{pose}.png"
        assert donor_path.read_bytes() == (ROOT.parent / "phase5.2" / "source" / donor_path.name).read_bytes()
        plate, registration = PHASE_52["register"](p0, load_rgb(donor_path))
        if pose == "read_down_shift":
            plate = PHASE_52["align_page_scan"](plate)
        frame = Image.composite(plate, p0, mask)
        assert_fixed(p0, frame, protected)
        print(f"{pose}: {registration}")
        frames[pose] = frame
    return frames


def render_tracks(p0, characters, character_matte, cues, protected):
    base_display = display(p0)
    protected_display = display(protected, Image.Resampling.NEAREST)
    rendered = []
    moments = {}
    stops = [start for start, *_ in TRACK[1:]] + [COUNT]
    for (start, pose, cue, opacity), stop in zip(TRACK, stops):
        for index in range(start, stop):
            frame = characters[pose]
            matte = character_matte if pose != "original" else Image.new("L", SIZE)
            if cue:
                ink, cue_matte = cues[cue]
                amount = opacity[index - start] if isinstance(opacity, tuple) else opacity
                cue_matte = cue_matte.point(lambda value: round(value * amount))
                frame = Image.composite(ink, frame, cue_matte)
                matte = ImageChops.lighter(matte, cue_matte)

            # Lanczos samples beyond the matte. Lock those output pixels back to P0.
            fixed = matte.point(lambda value: 0 if value else 255)
            fixed_display = display(fixed, Image.Resampling.NEAREST)
            output = Image.composite(base_display, display(frame), fixed_display)
            assert_fixed(p0, frame, fixed)
            assert_fixed(base_display, output, fixed_display)
            assert_fixed(p0, frame, protected)
            assert_fixed(base_display, output, protected_display)
            rendered.append(output)

            if index == start or index == COUNT - 1:
                name = "end-read" if index == COUNT - 1 else pose
                if cue:
                    name += "-" + cue.removeprefix("cue_").replace("_", "-")
                moments[index] = (name, frame)

    assert len(rendered) == COUNT
    assert moments[0][1].tobytes() == p0.tobytes()
    assert rendered[0].tobytes() == base_display.tobytes()
    assert moments[COUNT - 1][1].tobytes() == characters["read_down"].tobytes()
    assert all(frame.tobytes() == rendered[-1].tobytes() for frame in rendered[122:])
    return rendered, moments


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
    cues = chalk_frames(p0, character_matte, clearance)
    scene_holdouts = ImageChops.subtract(protected, clearance)
    for contour in (TITLE_AND_CLOUD, LEFT_FORMULA):
        scene_holdouts = ImageChops.lighter(scene_holdouts, PHASE_52["polygon"](contour))
    frames, moments = render_tracks(p0, characters, character_matte, cues, scene_holdouts)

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
