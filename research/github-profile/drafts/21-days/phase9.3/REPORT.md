# Phase 9.3 · 第九幕「Take your own place.」

以 Phase 9.2 为基线，保留五段叙事：读书预备、原画碰触、眩晕滑落、跨入空椅接书、独坐眨眼。

| 帧（含首尾） | 姿势 |
| --- | --- |
| 000–021 | `A_sneak` |
| 022–045 | `P0` |
| 046–063 | `A_ko_dizzy` |
| 064–079 | `A_ko_fall_out` |
| 080–097 | `A_step_takeover` |
| 098–113 | `A_settle_grab` |
| 114–145 | `E_seated_proud` |
| 146–154 | `E_seated_blink` |
| 155–203 | `E_seated_proud` |

## 原件与合成

- `A_sneak.png` 使用 4× `P0.png` 为编辑底图，以 Phase 9.2 的 `098-A_settle_grab.png` 为表情参考。内置 ImageGen 输出 `exec-d69ea3a1-f9aa-488a-87bb-77b603ab134a.png`，SHA-256 为 `449dcd4a4201e14791f26f03114d15d23d1d033b7bf0da1ccdaa4888570f50dd`。
- `A_step_takeover.png` 使用 4× Phase 9.1 的 `066-E_seated_proud.png` 为编辑底图，按顺序参考 4× Phase 9.2 的 `064-A_ko_fall_out.png`、Phase 8.3 的 `078-H_leap.png` 和 Phase 9.2 的 `080-A_step_takeover.png`。内置 ImageGen 输出 `exec-b2de7f70-4f90-4607-8307-90f28ca4c2e5.png`，SHA-256 为 `f3dd37cab269ea89330b21e8537b74082cb77267b62e85b5b9d838738817ea06`。
- 两张原件原样保存，其他七张源素材与 Phase 9.2 逐字节一致。两张新画面都以 0% 缩放差、0 px 平移配准。跨入画面整只仓鼠使用同一原件，仅在左耳附近局部扩展可编辑范围，帽、耳、躯干、后脚和尾巴均保持原件中的相对位置。
- Pillow 以羽化空间蒙版和 `Image.composite` 合成。第 046、064、080 帧共用第 080 帧清晰的无手遮挡蓝色 `C++` 书块。与 Phase 9.2 对照，第 046、064 帧的差异仅出现在书块蒙版内，第 022、098、114、146、203 帧逐像素一致。

## 验证

- 导出前按 386 × 372 原生尺寸与第 098、114、064 帧并排检查。第 000 帧双眼各有一个小高光、无可见眼白，闭口读书。后方仓鼠保留严肃眉眼并收回银色道具，碰触星和惊讶线已移除。第 080 帧能分辨完整的奶白肚皮和圆臀、两只前爪、两只粉色后脚和圆尾，左耳轮廓完整，书架露出且书页未被爪子遮挡。
- 灯和笔筒、右侧书堆、桌面以及蒙版外固定区域在原生和显示尺寸均为 0 像素差异。
- 使用 `xMidYMin slice` 输出 534 × 485。APNG 共 204 帧，每帧 1/30 s、`loop=0`，逐帧解码 RGB 与渲染逐字节一致。FFprobe 验证 MP4 为 534 × 485、30 fps、204 帧、6.800 s。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播约 15.2 秒。187 张合成器截图全部与对应渲染帧逐像素一致，观察到两轮完整的正向播放。
- 运行 `python build.py` 可重建九张原生关键帧、九宫格、APNG 和 MP4。

## ImageGen 提示词

### `A_sneak`

```text
Use case: precise-object-edit. Edit Image 1 (4× original panel). Image 2 supplies only the eye and closed mouth style. Preserve the illustration, original framing, exact lettering, all props, hat outlines, both hamsters' silhouettes, lighting and pencil grain. Make ONLY these local changes: the foreground reader looks down toward the open book with two solid shiny dark brown-black oval button eyes, each with ONE tiny circular white catchlight, absolutely zero white sclera. Soft curved brows, tiny calm closed w smile, match the feature scale and authentic eye shape of Image 2. Keep the background hamster's exact serious brows and facial features. Retract its existing small silver cartoon prop and paw rightward by 15–20 px on the native 386×372 grid, leaving a visible air gap. Fully erase the yellow contact star and the three orange surprise marks left of the reader, restoring surrounding fur and wall. Preserve the book and its crisp exact “C++” lettering. Output the complete same panel.
```

### `A_step_takeover`

```text
Use case: precise-object-edit. Edit Image 1 (4× clean scene), using Image 2 for exact Future hamster identity, expression, cap and the exposed empty chair and unheld book, and Image 3 for full airborne hamster anatomy. Image 4 shows the preceding draft's framing and the desired book anchor, but its character is missing both hind feet and tail. Replace the seated hamster with exactly ONE full-bodied Future hamster hopping RIGHT TO LEFT into the visibly empty dark blue-grey chair. Show a single coherent airborne silhouette at 386×372 native coordinates, body midpoint x205–225, cap top near y120, paws hovering down-left toward the book around x115–181 y230–248, rounded cream-white lower belly and orange rump extending down-right. Both distinct tiny pink HIND FEET must be visibly extended behind the rounded rump to the right, clear of chair and book, with the tiny round orange-cream tail nub above/between them. Show also BOTH front pink paws reaching down-left, visibly separated from the book. Four paws total. No character body part beyond x308. Forward-left lean, green-cream cap brim facing left, two pink ears, cheeky determined smile. Two subtle pencil motion arcs behind rump. Keep Image 1's beige wall and whole right shelf clean, original letters, title, crop, props and pencil texture. Keep the exact blue open “C++” book at the same coordinates, and its now-unheld silhouette and chair should look like Image 4. Nobody behind or alongside the hopping hamster. No star or silver prop. Complete full panel, same close-to-square aspect ratio.
```
