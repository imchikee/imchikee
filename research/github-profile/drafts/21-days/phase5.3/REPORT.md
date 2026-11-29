# Phase 5.3 · Study physics.

第五幕的独立审阅稿，基于 `work/profile-development` 的 `566e6d6d`。仓鼠仰看虫洞时，左侧黑板出现淡米白粉笔问号。眉眼舒展时，问号原地换成暖黄彩铅灯泡。灯泡随点头消退，仓鼠低头扫读《QUANTUM GRAVITY》，最后保持满意专注的读书姿势。视觉验收待用户确认。

## 双轨时间轴

30 fps，共 135 帧，4.500 秒。帧范围包含首尾，时间的右端是下一拍的起点。

| 帧 | 秒 | 角色轨 | 黑板轨 | 动作 |
| --- | --- | --- | --- | --- |
| 000–009 | 0.000–0.333 | `original` | 空 | P0 扶腮思索 |
| 010–012 | 0.333–0.433 | `look_up_in` | `cue_q_in` | 抬头，问号淡入 |
| 013–025 | 0.433–0.867 | `look_up` | `cue_q` | 凝视虫洞 |
| 026–038 | 0.867–1.300 | `look_up_breathe` | `cue_q` | 凝视时呼吸微动 |
| 039–044 | 1.300–1.500 | `look_up` | `cue_q` | 回稳，短暂停顿 |
| 045–048 | 1.500–1.633 | `look_up_in` | `cue_q_in` | 回转缓冲 4 帧，问号淡退 |
| 049–053 | 1.633–1.800 | `aha_in` | `cue_bulb_pop` | 眉眼舒展 5 帧，灯泡原地点亮 |
| 054–061 | 1.800–2.067 | `aha` | `cue_bulb_glow` | 笑开，灯泡光芒舒展 |
| 062–068 | 2.067–2.300 | `aha` | `cue_bulb_pop` | 光芒回落，保持喜悦 |
| 069–071 | 2.300–2.400 | `nod_in` | `cue_bulb_pop` | 笑眼起势，灯泡淡出 |
| 072–079 | 2.400–2.667 | `smile_nod` | 空 | 弯月笑眼轻点 |
| 080–083 | 2.667–2.800 | `nod_to_read` | 空 | 睁眼转向书页 |
| 084–087 | 2.800–2.933 | `read_in` | 空 | 低头 |
| 088–104 | 2.933–3.500 | `read_down` | 空 | 专注阅读 |
| 105–121 | 3.500–4.067 | `read_down_shift` | 空 | 轻扫右页 |
| 122–134 | 4.067–4.500 | `read_down` | 空 | 回看确认，停在低头读书 |

单程预览在读书姿势停住。独立 APNG 在第 134 帧显示完毕后从第 0 帧开始下一轮。九幕联播使用本幕的单程时长，在 4.500 秒直接切到下一幕。

## 原件与构图

`source/` 中的 11 张角色原件逐字节复用自 Phase 5.2。沿用其锚点搜索、`MaxFilter(17)` 外扩、`GaussianBlur(2.5)` 羽化和 `align_page_scan` 校正。除 `read_down_shift` 为 `(0%, 0, +1)` 外，其余角色均配准为 `(0%, 0, 0)`。

四张符号原件均为内置 ImageGen 的 `precise-object-edit` 局部编辑，原样保存在 `source/`。编辑目标为 P0 的 `(193, 92, 519, 358)` 裁切，含标题云底、左侧公式、绿帽和左耳等构图锚点。呼吸版以灯泡点亮原件的同一裁切为编辑目标。

| 原件 | 生成文件 |
| --- | --- |
| `source/cue_q_in.png` | `exec-17507bff-5bca-4e42-a7db-99f6530f2dfe.png` |
| `source/cue_q.png` | `exec-24f9d6d0-ff99-4f9a-8d4e-6931778e1720.png` |
| `source/cue_bulb_pop.png` | `exec-ba405762-d5ef-43c9-a7f6-792451e10fb5.png` |
| `source/cue_bulb_glow.png` | `exec-54c0a978-c4e6-4929-bcba-8ed9bc06db6f.png` |

生成目录为 `~/.codex/generated_images/01a22662-5fe7-75f3-b0b0-0115f42ce10e/`。

<details>
<summary>四张入选原件的提示词</summary>

前三张使用以下公共段落，并附上各自的一段。

```text
Use case: precise-object-edit. Image 1 is the edit target, a 326×266 crop of a vintage colored-pencil illustration. Return that exact rectangular crop, same framing, aspect and scale. Add exactly one small hand-drawn chalkboard cue centered at x=160 y=142 (49% from left, 53% from top), below the title and in the clear dark green patch between the rightmost end of the left equation and the green cap's upper-left slope, above the left ear. Total mark including any rays fits a 52×50 pixel area at input scale. Keep the lettering, cream cloud edge, chalk formulas, board tooth, green cap, and left ear precisely traced and fixed. Fine broken, irregular warm colored-pencil and powdery chalk pigment embedded in the dark green grain. Keep contrast soft and the silhouette legible. No smooth digital effects, giant symbol, neon, flat emoji, surrounding disk, extra text, or border.
```

### `cue_q_in`

```text
Draw a single faint, small early-stage ivory chalk question mark, about 18 px wide and 35 px tall, with a lightly sketched arc and a distinct dot. Quiet, still readable.
```

### `cue_q`

```text
Draw a single clear warm ivory chalk question mark, about 23 px wide and 42 px tall, with a softly irregular curved hook and a distinct dot. Use chalk with small visible breaks in the pigment like the equation nearby.
```

### `cue_bulb_pop`

```text
Draw a little vintage incandescent bulb, rounded cream and warm straw yellow colored pencil bulb about 25×34 px with a tiny warm gray screw base and fine broken warm-brown outline. Add four or five subtly drawn short cream-yellow chalk rays within the total 52×50 px footprint. Keep the board dark between rays. Same delicacy as the nearby chalk.
```

### `cue_bulb_glow`

```text
Use case: precise-object-edit. Image 1 is the edit target and the exact composition to trace. Return the exact same rectangular crop and framing. Make a nearly identical next animation cel of this tiny hand-drawn light bulb. Preserve the bulb envelope, outline, filament, screw base and every existing ray at the exact same positions, angles, and scale as image 1. The ONLY edit is a subtle breathing pulse: use a touch more warm straw-yellow colored-pencil pigment on the five existing rays and extend their OUTSIDE tips by about ten percent along their original angles. Keep the board dark between rays. Preserve the chalkboard tooth, title and its cloud edge, left chalk equation, green hat and left ear pixel-aligned. No new rays, no halo disk, no gradient, no digital smoothing, no extra marks.
```

</details>

## 合成与验证

P0 原生尺寸为 934 × 841。符号共用原生锚点 `(331, 208)`，位于左耳斜上方、绿帽左侧、`f_2 = …` 公式右上方及标题云底下方。符号轨允许范围为 `(303, 177, 363, 232)`，右下边界不含在内。四张符号的有效蒙版包围盒分别是 `(322, 193, 339, 228)`、`(321, 188, 342, 228)`、`(308, 180, 361, 228)` 和 `(306, 178, 362, 228)`。像素覆盖由局部原件的笔触亮度和暖色轮廓决定，按笔触覆盖率合成到 P0。两张灯泡使用同一份灯泡本体，光芒由对应原件提供。

- 放大检查标题云底、左侧公式、帽檐与左耳。问号弧线和点分离清楚，两种符号都与左侧公式保持间距，黑板颗粒延续到符号笔触之间，局部没有矩形边或色块接缝。
- 原生和 534 × 485 两种尺寸上，所有帧的有效蒙版之外与固定保护区的 RGB 差分为 0 像素。符号有效蒙版和角色蒙版的交集为空。标题、公式、虫洞、书堆和《QUANTUM GRAVITY》书封保持 P0。第 0 帧逐像素等于同尺寸 P0。第 122–134 帧逐像素一致，均为 `read_down`。
- 无损 APNG 逐帧解码与构建结果一致。尺寸 534 × 485，135 帧，每帧延时 `1/30 s`，循环标记 `0`。FFprobe 核实 MP4 为 534 × 485、30 fps、135 帧和 4.500 秒。

## Chrome 实播对比

本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 并排播放 Phase 5.2 与 5.3 的 APNG，并同时播放 Phase 5.3 的单程 MP4。两份 APNG 在约 9.66 秒内各取得 121 张合成器截图，全部逐像素匹配各自文件中的帧。MP4 在 Chrome 播放至 4.500 秒并停住，最后显示的画面时间为 4.466667 秒，对应第 134 帧。顿悟过渡的五帧均由 Chrome 实际呈现。

- 淡问号随抬头可见。清晰问号与暖黄灯泡原地交接，灯泡光线随笑开轻轻伸展，点头时已经退净。符号的尺寸在 534 × 485 下可读，视线仍先落在仓鼠的眉眼。
- Phase 5.2 的回转和初步顿悟共 4 帧，Phase 5.3 延长为 9 帧（300 ms）。并排实播时能分辨灯泡先随眉眼舒展点亮，再进入开口大笑。
- Phase 5.2 在这一轮内抬头并回到 P0。Phase 5.3 低头扫读后回看确认，在 `read_down` 多停 13 帧（433 ms）。MP4 保持这个画面，APNG 到下一轮才重新出现 P0。
- 逐像素对比 Phase 5.2 的对应姿势，Phase 5.3 的 16 个段落起点在完整角色蒙版内一致。实播与放大核查中，帽顶、帽檐、耳缘和脸颊保持单一轮廓。

## 复现

在此目录执行 `python3 build.py`，需要 Pillow 和支持 APNG、libx264 的 FFmpeg。脚本读取故事板原画、Phase 5.2 的配准及遮罩例程和本目录的 15 张原件，导出 17 张原生关键帧、无损 APNG、单程 MP4 及对照图。对照图每格为 534 × 485。
