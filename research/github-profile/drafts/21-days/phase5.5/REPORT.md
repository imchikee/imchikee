# Phase 5.5 · Study physics.

第五幕独立审阅稿，基于 Phase 5.4（`16cd3ca4e52a1a8dacfecd9e3b670445a040dc52`）。仓鼠在顿悟和点头之后带着笑意低头，津津有味地扫过《QUANTUM GRAVITY》书页，最后停在满足的阅读表情。待用户视觉验收。

## 原件

`source/` 共 15 张 PNG。以下 12 张逐字节复制自 [Phase 5.4](../phase5.4/source/)。

- 角色 `look_up_in`、`look_up`、`look_up_breathe`、`aha_in`、`aha`、`nod_in`、`smile_nod`、`nod_to_read`。
- 前景 `cue_q_in`、`cue_q`、`cue_bulb_pop`、`cue_bulb_glow`。

结尾三张使用内置 ImageGen 的 `precise-object-edit`。目标和连续性参考均缩到 `(209, 157, 826, 654)` 对应的 `617 × 497` 局部构图。生成原件按原分辨率保存，未修改生成文件的字节。ImageGen 原件保存于 `~/.codex/generated_images/01a22680-b427-7b22-9d2f-41b675a7e1bc/`。

| 原件 | 编辑目标 | 连续性参考 | ImageGen 文件 |
| --- | --- | --- | --- |
| [read_in.png](source/read_in.png) | Phase 5.4 `read_in` | Phase 5.4 `nod_to_read` | `exec-e57a4482-6476-446f-ab0d-9bd8dac0b13d.png` |
| [read_down.png](source/read_down.png) | Phase 5.4 `read_down` | Phase 5.5 `read_in` | `exec-0b427ba2-076d-4eca-8e9b-eba131faa579.png` |
| [read_down_shift.png](source/read_down_shift.png) | Phase 5.5 `read_down` | 同一原件 | `exec-687e9ff4-0529-48ba-9b87-8fef5ceb2208.png` |

## 前后对照

逐帧查看了原生像素局部和 `534 × 485` 完整画面。

- [084 `read_in`](keyframes/084-read_in.png) 的小平嘴改成明显上扬的露齿笑。头部保持低到一半的姿势，亮眼和红晕接住了点头时的喜悦。
- [088 `read_down`](keyframes/088-read_down.png) 保持深低头幅度和书缘爪尖。嘴角向上，眉形舒展，双眼保留深褐色和高光。比 084 的笑口更收敛，缩到 534 px 宽仍能读成满足的笑。
- [105 `read_down_shift`](keyframes/105-read_down_shift.png) 延续 088 的笑口和眉眼，脸和爪尖轻微向右扫读。第 122 帧回到 088 的构图并保持到 [134](keyframes/134-end-read.png)。

ImageGen 的扫读原件配准后，脸和爪尖实际向右偏了 9–12 个原生像素，并向上偏约 1 px。按实测位移修正脸和爪尖，固定周边彩绘。成片的双眼、鼻尖、笑口和爪尖向右移动 2–3 原生像素，垂直位移为 0。三张结尾姿势只叠加内脸和爪尖，084、088 的帽顶、双耳与脸颊外缘和 5.4 对应画面逐像素一致，105 的同一区域与新版 088 逐像素一致。放大检查时三个轮廓均为单线，无重影。

## 时间轴与验证

- [build.py](build.py) 完整沿用 Phase 5.4 的角色外扩与羽化（`MaxFilter(17)`、`GaussianBlur(2.5)`）、前景蒙版及 135 帧双轨时间轴。原生第 0 帧等于 P0，缩放后的首帧也与同规格 P0 逐像素相等。固定保护区差分为 0 像素。前 84 帧与 Phase 5.4 APNG 逐像素一致。第 122–134 帧逐像素等于新版 `read_down`。
- [loop.png](loop.png) 以 `534 × 485` 无损 APNG 导出，135 帧逐帧解码核对，每帧 `1/30 s`，总时长 `4.500 s`，`loop=0`。FFprobe 验证 [preview.mp4](preview.mp4) 同为 `534 × 485`、135 帧、30 fps、`4.500 s`。
- Chrome 158.0.8127.36 以 `534 × 485`、DPR 1 实播。APNG 的 93 张合成器截图全部逐像素匹配解码画面，包含三张新版读书姿势，并两次从结尾循环回 P0。MP4 播放至 `4.500 s` 正常结束，逐帧回调依次呈现全部 135 帧，末帧呈现时间为 `4.466667 s`。

在本目录执行 `python3 build.py` 可重建 17 张 `934 × 841` [关键帧](keyframes/)、APNG、MP4 和 [关键时刻对照图](key-moments.jpg)。构建使用 Pillow 和支持 APNG、libx264 的 FFmpeg。

## ImageGen 提示词

### `read_in.png`

```text
Use case: precise-object-edit. Image 1 is the edit target, a 617 × 497 native crop at (209,157,826,654). Return the whole single crop, same framing and proportions. Edit only the facial expression. Exactly trace the current head tilt and position, green cap and button, both ears, cheek silhouette, pencil hatching and whiskers, pink nose, navy QUANTUM GRAVITY book and pink paw at its current height and location. Preserve blackboard grain and chalk strokes with no camera motion. Warm vintage coarse colored pencil with dark espresso outlines. Keep both dark brown round eyes open and glossy with bright highlights and the gaze directed down toward the page. Paint a clear warm delighted smile with distinctly upturned corners, a broad readable soft W and a little pair of bright front teeth. Shape the mouth so it reads clearly in a composition scaled to 57%, with a small dark interior, two upturned tips, and a gently bowed lower edge. Use soft gently lifted brows and a hint of warm blush on the rounded cheeks. Preserve the hamster's size, recognizable features and artwork. No effects or added marks. Image 2 (nod_to_read) is solely acting continuity. Preserve the halfway-down head and existing eye-line and paw of image 1. Carry the happiness from the nod into a distinct friendly smile as the gaze settles down.
```

### `read_down.png`

```text
Use case: precise-object-edit. Image 1 is the edit target, a 617 × 497 native crop at (209,157,826,654). Return the whole single crop, same framing and proportions. Edit only the facial expression. Exactly trace the current head tilt and position, green cap and button, both ears, cheek silhouette, pencil hatching and whiskers, pink nose, navy QUANTUM GRAVITY book and pink paw at its current height and location. Preserve blackboard grain and chalk strokes with no camera motion. Warm vintage coarse colored pencil with dark espresso outlines. Keep both dark brown round eyes open and glossy with bright highlights and the gaze directed down toward the page. Paint a clear warm delighted smile with distinctly upturned corners, a broad readable soft W and a little pair of bright front teeth. Shape the mouth so it reads clearly in a composition scaled to 57%, with a small dark interior, two upturned tips, and a gently bowed lower edge. Use soft gently lifted brows and a hint of warm blush on the rounded cheeks. Preserve the hamster's size, recognizable features and artwork. No effects or added marks. Image 2 is the new happy read_in acting reference. Image 1 remains the exact template for geometry, bowed head, lower nose, eye-line, and tiny pink fingertips peeking just above the page. While clearly enjoying the book, use a slightly more settled, small open smile than image 2 (around 55–60 px wide and 19–24 px tall in the 617 × 497 template), maintaining visibly raised corners, small teeth and a warm contented expression. The smile must have a distinct lower arc, and both eyes must remain lively, jet-brown, open and round. Preserve every background, cap, ear and book feature.
```

### `read_down_shift.png`

```text
Use case: precise-object-edit. Only one single colored-pencil cel. Image 1 is the sole edit target. Match this exact rectangular 617 × 497 crop from native rectangle (209,157,826,654). Create the near-identical next held pose by tracing the facial features (the entire pair of eyebrows, eye outlines and highlights, nose, whisker roots, both cheeks' blush, and entire smile including corners, mouth interior and front teeth) 3 px toward image-right, 0 px vertically, in these reference coordinates, and move the tiny pair of pink fingertips 3 px image-right along the fixed page edge. The effect is an extremely subtle rightward scan, less than one tenth of an eye width. Keep every facial shape, size, pigment, gaze, and especially the exact contented smile and mouth openness, both lively wide-open dark eyes, and the lightly arched brows identical to image 1. Preserve the pose, fur silhouette, both ears, green cap, pencil grain, book letters and position, board, chalk marks, camera, and all artwork outside of the inner face and tiny pink fingertips of image 1 precisely. Maintain the exact level of head bow, no angle or lighting changes. Use the original colors and coarse colored pencil strokes.
```
