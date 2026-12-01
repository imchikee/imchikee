"""Build pure-vector SVG heroes with embedded animated 39.90s 9-act WebP comic (< 4.7 MB for GitHub Camo)."""

from pathlib import Path
import base64
import io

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


def desktop_svg(webp_b64: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 495" width="900" height="495" role="img" aria-label="Hi, I'm Chikee. Software, close to the system. Still learning. C++ in 21 days.">
  <defs>
    <clipPath id="stage-clip">
      <rect x="372" y="14" width="514" height="467" rx="6" ry="6"/>
    </clipPath>
  </defs>
  <rect width="900" height="495" rx="12" ry="12" fill="#0d1117"/>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <text x="24" y="118" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" letter-spacing="2" fill="#8dcfba">HELLO, I'M</text>
    <text x="20" y="206" font-size="84" font-weight="700" letter-spacing="-4.5" fill="#eff4ed">Chikee<tspan fill="#e6b86c">.</tspan></text>
    <text x="24" y="262" font-size="21" font-weight="400" fill="#e6edf3">Software, close to the system.</text>
    <text x="24" y="302" font-size="18" font-weight="400" fill="#9198a1">Still learning.</text>
    <text x="24" y="344" font-size="12" font-weight="400" letter-spacing="1.08" fill="#8dcfba">C++ IN 21 DAYS</text>
  </g>
  <image x="372" y="14" width="514" height="467" preserveAspectRatio="xMidYMid slice" clip-path="url(#stage-clip)" href="data:image/webp;base64,{webp_b64}"/>
</svg>
'''


def mobile_svg(webp_b64: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 652" width="448" height="652" role="img" aria-label="Hi, I'm Chikee. Software, close to the system. Still learning. C++ in 21 days.">
  <defs>
    <clipPath id="stage-clip-m">
      <rect x="14" y="256" width="420" height="382" rx="6" ry="6"/>
    </clipPath>
  </defs>
  <rect width="448" height="652" rx="12" ry="12" fill="#0d1117"/>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <text x="18" y="34" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="12" letter-spacing="2" fill="#8dcfba">HELLO, I'M</text>
    <text x="15" y="114" font-size="74" font-weight="700" letter-spacing="-4" fill="#eff4ed">Chikee<tspan fill="#e6b86c">.</tspan></text>
    <text x="18" y="162" font-size="20" font-weight="400" fill="#e6edf3">Software, close to the system.</text>
    <text x="18" y="196" font-size="17" font-weight="400" fill="#9198a1">Still learning.</text>
    <text x="18" y="232" font-size="12" font-weight="400" letter-spacing="1.08" fill="#8dcfba">C++ IN 21 DAYS</text>
  </g>
  <image x="14" y="256" width="420" height="382" preserveAspectRatio="xMidYMid slice" clip-path="url(#stage-clip-m)" href="data:image/webp;base64,{webp_b64}"/>
</svg>
'''


def pick_best_svg(frames, durations, builder, size, label):
    for q in (82, 78, 74, 70, 66, 62):
        raw = encode_animated_webp(frames, durations, quality=q, size=size)
        b64 = base64.b64encode(raw).decode("ascii")
        svg_text = builder(b64)
        svg_bytes = svg_text.encode("utf-8")
        print(f"  [{label}] q={q}: webp={len(raw)/1024:.1f} KB -> svg={len(svg_bytes)/1024:.1f} KB")
        if len(svg_bytes) <= MAX_SVG_BYTES:
            return svg_text, q, len(svg_bytes)
    raise RuntimeError(f"Could not fit {label} under {MAX_SVG_BYTES} bytes")


def main():
    runs = load_stage_runs()
    frames = [img for img, _ in runs]
    durations = compute_durations(runs)
    print(f"Loaded {len(frames)} VFR frames ({sum(durations)/1000:.2f}s)")

    # Desktop SVG (528x480 comic embedded inside crisp 900x480 vector SVG)
    desk_svg, dq, dbytes = pick_best_svg(frames, durations, desktop_svg, (528, 480), "desktop")
    (GITHUB_ASSETS / "hero-dark.svg").write_text(desk_svg)
    desk_still = desktop_svg(base64.b64encode(encode_still_webp(frames[0], 90, (528, 480))).decode("ascii"))
    (GITHUB_ASSETS / "hero-dark-still.svg").write_text(desk_still)

    # Mobile SVG (448x407 comic embedded inside crisp 448x656 vector SVG)
    mob_svg, mq, mbytes = pick_best_svg(frames, durations, mobile_svg, (448, 407), "mobile")
    (GITHUB_ASSETS / "hero-mobile-dark.svg").write_text(mob_svg)
    mob_still = mobile_svg(base64.b64encode(encode_still_webp(frames[0], 90, (448, 407))).decode("ascii"))
    (GITHUB_ASSETS / "hero-mobile-dark-still.svg").write_text(mob_still)

    print(
        f"DONE: hero-dark.svg ({dbytes/1024:.1f} KB, q={dq}), "
        f"hero-dark-still.svg ({len(desk_still)/1024:.1f} KB), "
        f"hero-mobile-dark.svg ({mbytes/1024:.1f} KB, q={mq}), "
        f"hero-mobile-dark-still.svg ({len(mob_still)/1024:.1f} KB)"
    )


if __name__ == "__main__":
    main()
