"""Compose full 39.90s 9-act GitHub Profile hero MP4s, contact sheet, and portable zero-JS animated WebP heroes."""

from pathlib import Path
import json
import subprocess

from PIL import Image, ImageDraw, ImageFont

PHASE = Path(__file__).resolve().parent
ROOT = PHASE.parent
TMP = PHASE / "tmp-chrome"
GITHUB_ASSETS = ROOT / "github" / "assets"

FPS = 30
ACTS_4_9 = (
    (4, "phase4.2"),
    (5, "phase5.5"),
    (6, "phase6.7"),
    (7, "phase7.8"),
    (8, "phase8.3"),
    (9, "phase9.4"),
)
TITLES = (
    "1 | 1.50 s | Days 1-10: The basics.",
    "2 | 4.70 s | Days 11-21: More C++.",
    "3 | 8.20 s | Days 22-697: Build things.",
    "4 | 12.40 s | Days 698-3648: Learn together.",
    "5 | 17.50 s | Days 3649-7781: Study physics.",
    "6 | 21.80 s | Days 7782-14611: Study biology.",
    "7 | 25.60 s | Day 14611: Reverse aging.",
    "8 | 30.70 s | Day 14611 -> Day 21: Go back.",
    "9 | 38.00 s | Day 21: Take your own place.",
)


def build_contact_sheet():
    tiles = [Image.open(TMP / f"peak-act{i}.png").convert("RGB") for i in range(1, 10)]
    w, h = tiles[0].size
    gap, heading = 8, 28
    cols, rows = 3, 3
    grid = Image.new("RGB", (cols * (w + gap) + gap, rows * (h + heading + gap) + gap), "#f1e7d7")
    draw = ImageDraw.Draw(grid)
    font = ImageFont.load_default(size=16)
    for idx, (title, tile) in enumerate(zip(TITLES, tiles)):
        x = gap + (idx % cols) * (w + gap)
        y = gap + (idx // cols) * (h + heading + gap)
        draw.text((x + 4, y + 4), title, fill="#442b20", font=font)
        grid.paste(tile, (x, y + heading))
    out = PHASE / "9-acts-contact-sheet.jpg"
    grid.save(out, quality=94, subsampling=0)
    print(f"Wrote {out.name} ({out.stat().st_size / 1024:.1f} KB)")


def load_all_stage_frames():
    """Return deduplicated list of (RGB Image, hold_count_at_30fps) for all 1197 frames (39.90s)."""
    runs: list[tuple[Image.Image, int]] = []
    prev_bytes = None

    def push(img: Image.Image):
        nonlocal prev_bytes
        raw = img.tobytes()
        if raw == prev_bytes and runs:
            prev_img, count = runs[-1]
            runs[-1] = (prev_img, count + 1)
        else:
            runs.append((img.copy(), 1))
            prev_bytes = raw

    # Acts 1-3 from Chrome canvas dump (309 frames = 10.30s)
    acts1to3 = sorted((TMP / "acts1to3").glob("*.png"))
    assert len(acts1to3) == 309, len(acts1to3)
    for p in acts1to3:
        with Image.open(p) as im:
            push(im.convert("RGB"))

    # Acts 4-9 from approved lossless APNGs (888 frames = 29.60s)
    for act_num, phase_dir in ACTS_4_9:
        apng_path = ROOT / phase_dir / "loop.png"
        with Image.open(apng_path) as apng:
            for idx in range(apng.n_frames):
                apng.seek(idx)
                push(apng.convert("RGB"))

    total_frames = sum(c for _, c in runs)
    assert total_frames == 1197, total_frames
    print(f"Loaded all {total_frames} frames ({total_frames/FPS:.2f}s) -> {len(runs)} VFR visual runs")
    return runs


def rounded_stage_mask(w: int, h: int, radius: int = 3) -> Image.Image:
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    return mask


def compose_hero_runs(shell_path: Path, stage_rect: dict, runs):
    shell = Image.open(shell_path).convert("RGB")
    sw, sh = shell.size
    # Ensure even dimensions for H.264 MP4 compatibility while keeping hero exact.
    ew = sw + (sw % 2)
    eh = sh + (sh % 2)
    if (ew, eh) != (sw, sh):
        bg = shell.getpixel((0, 0))
        padded = Image.new("RGB", (ew, eh), bg)
        padded.paste(shell, (0, 0))
        shell = padded

    rx = round(stage_rect["x"])
    ry = round(stage_rect["y"])
    rw = round(stage_rect["width"])
    rh = round(stage_rect["height"])
    mask = rounded_stage_mask(rw, rh, radius=3)

    composed = []
    for stage_img, count in runs:
        frame = shell.copy()
        resized = stage_img.resize((rw, rh), Image.Resampling.LANCZOS) if stage_img.size != (rw, rh) else stage_img
        frame.paste(resized, (rx, ry), mask)
        composed.append((frame, count))
    return composed, shell.size


def export_mp4(composed, size, out_path: Path):
    w, h = size
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24",
        "-video_size", f"{w}x{h}", "-framerate", str(FPS),
        "-i", "-", "-an",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for frame, count in composed:
        raw = frame.tobytes()
        for _ in range(count):
            proc.stdin.write(raw)
    proc.stdin.close()
    assert proc.wait() == 0, f"ffmpeg failed for {out_path}"
    print(f"Wrote {out_path.name} ({w}x{h}, 39.90s, {out_path.stat().st_size / 1024:.1f} KB)")


def export_animated_webp(composed, out_path: Path, quality: int = 80):
    frames = [img for img, _ in composed]
    # Compute exact cumulative ms boundaries so total duration equals 39900 ms.
    durations = []
    cum_frames = 0
    prev_ms = 0
    for _, count in composed:
        cum_frames += count
        cur_ms = round(cum_frames * 1000 / FPS)
        durations.append(max(20, cur_ms - prev_ms))
        prev_ms = cur_ms
    frames[0].save(
        out_path,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        lossless=False,
        quality=quality,
        method=4,
    )
    print(f"Wrote {out_path.name} ({len(frames)} VFR frames, {sum(durations)/1000:.2f}s, {out_path.stat().st_size / 1024:.1f} KB)")


def main():
    meta = json.loads((TMP / "meta.json").read_text())
    build_contact_sheet()
    runs = load_all_stage_frames()
    GITHUB_ASSETS.mkdir(parents=True, exist_ok=True)

    for theme in ("light", "dark"):
        for mobile in (False, True):
            label = f"{'mobile' if mobile else 'desktop'}-{theme}"
            hero_name = f"hero{'-mobile' if mobile else ''}-{theme}"
            composed, size = compose_hero_runs(TMP / f"shell-{label}.png", meta["shells"][label]["stage"], runs)
            # Save first frame still PNG for prefers-reduced-motion fallback.
            composed[0][0].save(GITHUB_ASSETS / f"{hero_name}-still.png", optimize=True)
            # Save full 39.9s MP4 for desktop light & dark review.
            if not mobile:
                export_mp4(composed, size, PHASE / f"full-9-acts-hero-{theme}.mp4")
            # Save portable zero-JS animated WebP for GitHub README draft preview.
            export_animated_webp(composed, GITHUB_ASSETS / f"{hero_name}.webp", quality=80)


if __name__ == "__main__":
    main()
