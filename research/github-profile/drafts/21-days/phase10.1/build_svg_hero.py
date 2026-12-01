"""Build pure-vector SVG heroes with embedded animated 39.90s 9-act WebP comic (< 4.7 MB for GitHub Camo)."""

from pathlib import Path
import base64
import io
import re
import sys

from PIL import Image

PHASE = Path(__file__).resolve().parent
ROOT = PHASE.parent
GITHUB_ASSETS = ROOT / "github" / "assets"
ACTS13_DIR = Path("/tmp/hero-svg-build/acts1to3")

FPS = 30
MAX_SVG_BYTES = 4_700_000  # Safely under GitHub Camo's 5 MB limit
ACTS_4_9 = (
    (4, "phase4.2"),
    (5, "phase5.5"),
    (6, "phase6.7"),
    (7, "phase7.8"),
    (8, "phase8.3"),
    (9, "phase9.4"),
)


def load_stage_runs():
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

    acts13 = sorted(ACTS13_DIR.glob("*.png"))
    assert len(acts13) == 309, len(acts13)
    for p in acts13:
        with Image.open(p) as im:
            push(im.convert("RGB"))

    for _, phase_dir in ACTS_4_9:
        with Image.open(ROOT / phase_dir / "loop.png") as apng:
            for idx in range(apng.n_frames):
                apng.seek(idx)
                push(apng.convert("RGB"))

    total = sum(c for _, c in runs)
    assert total == 1197, total
    return runs


def compute_durations(runs):
    durations = []
    cum = 0
    prev_ms = 0
    for _, count in runs:
        cum += count
        cur_ms = round(cum * 1000 / FPS)
        durations.append(max(20, cur_ms - prev_ms))
        prev_ms = cur_ms
    return durations


def encode_animated_webp(frames, durations, quality: int, size=None) -> bytes:
    imgs = [f.resize(size, Image.Resampling.LANCZOS) if size and f.size != size else f for f in frames]
    buf = io.BytesIO()
    imgs[0].save(
        buf,
        format="WEBP",
        save_all=True,
        append_images=imgs[1:],
        duration=durations,
        loop=0,
        lossless=False,
        quality=quality,
        method=4,
    )
    return buf.getvalue()


def encode_still_webp(frame, quality: int = 90, size=None) -> bytes:
    img = frame.resize(size, Image.Resampling.LANCZOS) if size and frame.size != size else frame
    buf = io.BytesIO()
    img.save(buf, format="WEBP", lossless=False, quality=quality, method=6)
    return buf.getvalue()


THEMES = {
    "dark": {
        "bg": "#0d1117",
        "hello": "#8dcfba",
        "name": "#eff4ed",
        "dot": "#e6b86c",
        "tagline": "#e6edf3",
        "frame_stroke": "#30363d",
    },
    "light": {
        "bg": "#ffffff",
        "hello": "#357e6b",
        "name": "#183f3d",
        "dot": "#c98932",
        "tagline": "#1f2328",
        "frame_stroke": "#dbe6e0",
    },
}


def desktop_svg(webp_b64: str, theme: str = "dark") -> str:
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 495" width="900" height="495" role="img" aria-label="Hi, I'm Chikee. Software, close to the system.">
  <defs>
    <clipPath id="stage-clip">
      <rect x="372" y="14" width="514" height="467" rx="8" ry="8"/>
    </clipPath>
  </defs>
  <rect width="900" height="495" rx="12" ry="12" fill="{c['bg']}"/>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <text x="19.5" y="174" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" letter-spacing="2" fill="{c['hello']}">HELLO, I'M</text>
    <text x="16.5" y="262" font-size="84" font-weight="700" letter-spacing="-4.5" fill="{c['name']}">Chikee<tspan fill="{c['dot']}">.</tspan></text>
    <text x="19" y="316" font-size="21" font-weight="400" fill="{c['tagline']}">Software, close to the system.</text>
  </g>
  <image x="372" y="14" width="514" height="467" preserveAspectRatio="xMidYMid slice" clip-path="url(#stage-clip)" href="data:image/webp;base64,{webp_b64}"/>
  <rect x="372.5" y="14.5" width="513" height="466" rx="8" ry="8" fill="none" stroke="{c['frame_stroke']}" stroke-width="1"/>
</svg>
'''


def mobile_svg(webp_b64: str, theme: str = "dark") -> str:
    c = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 586" width="448" height="586" role="img" aria-label="Hi, I'm Chikee. Software, close to the system.">
  <defs>
    <clipPath id="stage-clip-m">
      <rect x="14" y="190" width="420" height="382" rx="8" ry="8"/>
    </clipPath>
  </defs>
  <rect width="448" height="586" rx="12" ry="12" fill="{c['bg']}"/>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <text x="22" y="34" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" letter-spacing="2" fill="{c['hello']}">HELLO, I'M</text>
    <text x="18" y="112" font-size="74" font-weight="700" letter-spacing="-4" fill="{c['name']}">Chikee<tspan fill="{c['dot']}">.</tspan></text>
    <text x="22" y="160" font-size="20" font-weight="400" fill="{c['tagline']}">Software, close to the system.</text>
  </g>
  <image x="14" y="190" width="420" height="382" preserveAspectRatio="xMidYMid slice" clip-path="url(#stage-clip-m)" href="data:image/webp;base64,{webp_b64}"/>
  <rect x="14.5" y="190.5" width="419" height="381" rx="8" ry="8" fill="none" stroke="{c['frame_stroke']}" stroke-width="1"/>
</svg>
'''


def extract_webp_b64(svg_path: Path) -> str:
    text = svg_path.read_text(encoding="utf-8")
    m = re.search(r'href="data:image/webp;base64,([^"]+)"', text)
    if not m:
        raise RuntimeError(f"No embedded WebP found in {svg_path}")
    return m.group(1)


def pick_best_webp_b64(frames, durations, builder, size, label):
    for q in (82, 78, 74, 70, 66, 62):
        raw = encode_animated_webp(frames, durations, quality=q, size=size)
        b64 = base64.b64encode(raw).decode("ascii")
        svg_bytes = builder(b64, "dark").encode("utf-8")
        print(f"  [{label}] q={q}: webp={len(raw)/1024:.1f} KB -> svg={len(svg_bytes)/1024:.1f} KB")
        if len(svg_bytes) <= MAX_SVG_BYTES:
            return b64, q
    raise RuntimeError(f"Could not fit {label} under {MAX_SVG_BYTES} bytes")


def main():
    retemplate = "--retemplate" in sys.argv or not ACTS13_DIR.exists()
    if retemplate:
        print("Reusing existing embedded WebP payloads from github/assets/hero-*-dark*.svg...")
        desk_b64 = extract_webp_b64(GITHUB_ASSETS / "hero-dark.svg")
        desk_still_b64 = extract_webp_b64(GITHUB_ASSETS / "hero-dark-still.svg")
        mob_b64 = extract_webp_b64(GITHUB_ASSETS / "hero-mobile-dark.svg")
        mob_still_b64 = extract_webp_b64(GITHUB_ASSETS / "hero-mobile-dark-still.svg")
    else:
        runs = load_stage_runs()
        frames = [img for img, _ in runs]
        durations = compute_durations(runs)
        print(f"Loaded {len(frames)} VFR frames ({sum(durations)/1000:.2f}s)")
        desk_b64, _ = pick_best_webp_b64(frames, durations, desktop_svg, (528, 480), "desktop")
        desk_still_b64 = base64.b64encode(encode_still_webp(frames[0], 90, (528, 480))).decode("ascii")
        mob_b64, _ = pick_best_webp_b64(frames, durations, mobile_svg, (448, 407), "mobile")
        mob_still_b64 = base64.b64encode(encode_still_webp(frames[0], 90, (448, 407))).decode("ascii")

    for theme in ("dark", "light"):
        (GITHUB_ASSETS / f"hero-{theme}.svg").write_text(desktop_svg(desk_b64, theme))
        (GITHUB_ASSETS / f"hero-{theme}-still.svg").write_text(desktop_svg(desk_still_b64, theme))
        (GITHUB_ASSETS / f"hero-mobile-{theme}.svg").write_text(mobile_svg(mob_b64, theme))
        (GITHUB_ASSETS / f"hero-mobile-{theme}-still.svg").write_text(mobile_svg(mob_still_b64, theme))

    for name in (
        "hero-dark.svg", "hero-light.svg",
        "hero-dark-still.svg", "hero-light-still.svg",
        "hero-mobile-dark.svg", "hero-mobile-light.svg",
        "hero-mobile-dark-still.svg", "hero-mobile-light-still.svg",
    ):
        size_kb = (GITHUB_ASSETS / name).stat().st_size / 1024
        print(f"  wrote {name}: {size_kb:.1f} KB")


if __name__ == "__main__":
    main()
