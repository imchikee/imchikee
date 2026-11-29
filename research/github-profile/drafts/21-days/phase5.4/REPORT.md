# Phase 5.4 · Study physics.

第五幕独立审阅稿，基于 `d927944e4c9cf576e7cee38e5082289b01a9f493`。仓鼠仰看虫洞时，暖金色问号从左耳上方弹出。眉眼舒展时，问号原地切成复古灯泡。灯泡的六根光芒随着笑容舒展，点头时消退。仓鼠低头扫读，最终停在满意专注的 `read_down` 姿势。视觉验收待用户确认。

## 前景符号与实测

以合成前景中覆盖率至少 50% 的设色像素计高，灯泡包含玻璃、螺口与光芒。柔晕不计入高度。旧稿和新稿采用相同的覆盖率阈值。

| 原件 | 5.3 原生高度 | 5.4 原生高度 | 5.3 → 5.4 显示高度 | 5.4 原生设色包围盒 |
| --- | ---: | ---: | ---: | --- |
| `cue_q_in.png` | 34 px | 56 px | 19 → 32 px | `(328, 194, 362, 250)` |
| `cue_q.png` | 39 px | 88 px | 22 → 50 px | `(321, 178, 370, 266)` |
| `cue_bulb_pop.png` | 48 px | 89 px | 27 → 51 px | `(289, 177, 400, 266)` |
| `cue_bulb_glow.png` | 49 px | 90 px | 28 → 51 px | `(287, 176, 402, 266)` |

5.3 的稳定问号实测为 39 px，含光芒的灯泡为 48–49 px。以实测高度再乘 2.5 会超出本轮指定的 75–88 px 与 85–100 px。成片按指定区间取尺寸。在 534 × 485 下，稳定问号的设色覆盖约为旧稿的 9 倍，灯泡约为 5 倍。稳定问号和两个灯泡状态的登记中心在 `(345, 222)` 附近，为笑开时抬高的左耳多留 3 px。

用 534 × 485、DPR 1 查看第 013 帧 `look_up-q` 与第 054 帧 `aha-bulb-glow`，并与 5.3 同帧并排比较。5.3 问号的白细线与公式接近，需要在黑板上找。5.4 的暖金色、深棕边与独立圆点可以独立读成问号。5.3 的小灯泡要看近才分得出玻璃与螺口。5.4 的外轮廓、灯丝、灰棕螺口与六短芒在正常观看尺寸下均可辨认。帽檐与左耳仍是单一轮廓，光晕边缘融进原有的黑板颗粒。

## 源文件与合成

`source/` 含 15 张 PNG。11 张人物姿势逐字节复制自 Phase 5.3。另四张来自内置 ImageGen，透明 RGBA 原件逐字节保留。

| 原件 | ImageGen 生成文件 |
| --- | --- |
| [cue_q_in.png](source/cue_q_in.png) | `exec-6e5a0919-a433-477a-b5e6-8a9e207219a0.png` |
| [cue_q.png](source/cue_q.png) | `exec-32cf52c5-ff8b-4cb0-8fd9-e497bad53def.png` |
| [cue_bulb_pop.png](source/cue_bulb_pop.png) | `exec-73b25857-8928-4854-818b-90adbff0bd6b.png` |
| [cue_bulb_glow.png](source/cue_bulb_glow.png) | `exec-4d774dc5-f724-45e4-ac0a-057fbaae0592.png` |

原件生成目录为 `~/.codex/generated_images/01a22670-15ad-7d22-8526-235475f235eb/`。

[build.py](build.py) 沿用 Phase 5.2 人物配准、外扩羽化及扫页校正，并直接读取 Phase 5.3 的双轨时间轴。先合成人物，再在 `(278, 170, 425, 292)` 的开口内叠加前景。脚本通过原件透明度提取彩铅笔迹，略拉开问号弧线和圆点。两个灯泡共用点亮原件的同一灯泡本体，六根短芒取自对应原件。按笔迹生成暖色柔晕，并在保护轮廓前渐隐。标题、左侧 `f_2 =` 主公式和帽耳均有专用保护区。显示降采样之后，帽耳还从当前人物姿势恢复，避免滤波把相邻光色卷入轮廓。

## ImageGen 提示词

使用内置 ImageGen 分四次生成，均启用透明背景。下列公共段落后接对应的原件段落。

```text
Use case: illustration-story. A single isolated sprite on genuine transparent alpha, for a vintage children's picture book about a hamster studying physics. Hand-painted warm colored pencil with clearly visible paper-tooth grain and directional pencil strokes in the pigments, broad deep espresso-brown hand-drawn outline as on a cartoon animal's ear, high-contrast, rounded and immediately readable when scaled to about 50 pixels tall. Bounded soft warm edge glow, outdoors-free, board-free, paper-background-free. Center the entire mark and leave transparent margins. No typography besides the requested mark, no stickers or white rim, no emoji rendering, no gradient inside the object, no 3D or neon.
```

### `cue_q_in.png`

```text
One plump amber-gold question mark, tilted subtly counterclockwise about 9 degrees, large distinct round dot with a small gap. Cream colored pencil glints toward the upper left. Very soft, restrained amber halo behind the mark.
```

### `cue_q.png`

```text
One upright plump golden yellow question mark, curved hook and a distinct large rounded dot, unmistakable silhouette. Bright buttery gold, amber shading and cream colored-pencil highlight in the top-left interior. Very soft, restrained amber halo behind the mark.
```

### `cue_bulb_pop.png`

```text
One upright, round, vintage incandescent light bulb. Bright butter-yellow glass, warm cream colored-pencil highlights and a simple dark amber W-like filament, short muted warm taupe-gray screw cap with legible drawn screw threads. Exactly six warm golden tapered short colored-pencil rays, placed symmetrically in three mirrored pairs (upper diagonals, side horizontals, lower diagonals), open vertical space above the bulb. Strong clear contour on the bulb. Minimal soft warm glow behind the whole illustration.
```

### `cue_bulb_glow.png`

```text
One upright, round, vintage incandescent light bulb. Bright butter-yellow glass, warm cream colored-pencil highlights and a simple dark amber W-like filament, short muted warm taupe-gray screw cap with legible drawn screw threads. Exactly six bright golden tapered colored-pencil rays, placed symmetrically in three mirrored pairs (upper diagonals, side horizontals, lower diagonals), open vertical space above the bulb. Rays should be slightly elongated with bright tips, a visibly warm but soft feathered golden aura, strongest near the glass. Strong clear contour on the bulb.
```

## 时间轴与验证

- 沿用 Phase 5.3 的全部 135 帧角色与符号节拍。第 045–048 帧保留 4 帧 `look_up_in`，第 049–053 帧保留 5 帧 `aha_in`。第 122–134 帧保持同一张 `read_down`。完整节拍见 [Phase 5.3 时间轴](../phase5.3/REPORT.md#双轨时间轴)。
- 第 0 帧逐像素等于 P0，第 134 帧逐像素等于对应的 `read_down`。原生关键帧和全部显示帧在固定区的 RGB 差分均为 0 像素，覆盖标题、左侧主公式、书堆及右侧虫洞。与 Phase 5.3 的对应帧比较，符号开口以外及帽檐、左耳保护区的 RGB 差分也为 0 像素。
- [loop.png](loop.png) 为无损 APNG，534 × 485，135 帧，每帧精确为 1/30 秒，共 4.500 秒，`loop=0`。构建逐帧解码核对。FFprobe 确认 [preview.mp4](preview.mp4) 的尺寸、帧率、帧数与时长相同。
- Chrome 158.0.8127.36 以 534 × 485、DPR 1 并排实播两版 APNG。每版 116 张合成器截图全部与各自 APNG 的解码画面逐像素匹配，其中包含问号定格、灯泡舒展与回到 P0。MP4 实播于 4.500 秒结束，逐帧回调呈现了第 045–054 帧，最后呈现时间 4.466667 秒，对应第 134 帧。

在此目录运行 `python3 build.py` 可重建 17 张 934 × 841 的 [关键帧](keyframes/)、无损 APNG、MP4 与 [关键时刻对照图](key-moments.jpg)。对照图每格为 534 × 485。构建需要 Pillow 和支持 APNG、libx264 的 FFmpeg。
