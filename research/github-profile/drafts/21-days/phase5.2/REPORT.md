# Phase 5.2 · Study physics.

第五幕过渡补帧与微动作原型，基于 `work/profile-development` 的 `12d1351`。复用 Phase 5.1 的六张角色姿势原件，保留同一张 934 × 841 的开场原画 `P0` 和 534 × 485 满幅取景。视觉验收待用户确认。

## 相对 Phase 5.1 的调整

- 在仰看回转与顿悟之间加 `aha_in`，眉眼先舒展，嘴从微张过渡到笑开。在顿悟与点头之间加 `nod_in`，苹果肌从下方挤起带高光的笑眼，再接全闭弯月眼。
- 从 `smile_nod` 经温和睁眼的 `nod_to_read` 直接转向书页，去掉夹在两者之间的 6 帧皱眉 `P0`。最后用 `settle_in` 逐步抬头、扶腮、收拢眉毛。
- 在原先持续 30 帧的仰看与持续 34 帧的低头阅读里插入一拍微动作，再回到原姿势。用鼻尖红色像素重心估计，仰看呼吸向上约 2.7 个原生像素，扫读向右约 2.8 个原生像素。头与脸同时运动，小爪随动作略动。
- 过渡姿势分别停留 2 或 3 帧，凝视和阅读内部保留较长拍点。每帧只使用一个角色姿势，外沿羽化只用于与固定原画贴合。

## 时间轴

135 帧，30 fps，共 4.500 秒。范围包含首尾帧。

| 帧 | 姿势 | 动作 |
| --- | --- | --- |
| 000–009 | `original` | 原画扶腮 |
| 010–012 | `look_up_in` | 起势抬头 |
| 013–025 | `look_up` | 凝视虫洞 |
| 026–037 | `look_up_breathe` | 略抬头，扶腮小爪轻抵脸颊 |
| 038–044 | `look_up` | 仰看回稳 |
| 045–046 | `look_up_in` | 从仰看回转 |
| 047–048 | `aha_in` | 舒展眉眼，微张嘴 |
| 049–060 | `aha` | 睁眼、笑开，灵光一闪 |
| 061–062 | `nod_in` | 降低脸部，收笑，苹果肌向上挤眼 |
| 063–069 | `smile_nod` | 弯月笑眼轻点 |
| 070–072 | `nod_to_read` | 温和睁眼、转向书页 |
| 073–075 | `read_in` | 继续低头，小爪放低 |
| 076–090 | `read_down` | 低头阅读 |
| 091–104 | `read_down_shift` | 随书页轻扫，爪尖微动 |
| 105–112 | `read_down` | 回看确认 |
| 113–115 | `read_in` | 起势抬头 |
| 116–118 | `settle_in` | 抬头扶腮，眉眼回到思索 |
| 119–134 | `original` | 回到 P0，接下一轮 |

## ImageGen 原件

从 `../phase5.1/source/` 逐字节复制 `look_up_in.png`、`look_up.png`、`aha.png`、`smile_nod.png`、`read_in.png`、`read_down.png`。六张入选稿均来自内置 ImageGen 的 `precise-object-edit`，每次提供两张图。编辑目标及相邻姿势参考均使用原生画面局部 `(209, 157, 826, 654)` 的 617 × 497 构图。P0 参考直接取自原画，其余参考由上一阶段原件缩到同尺寸。生成文件原样复制到 `source/`，保留原始分辨率。

生成位置为 `~/.codex/generated_images/01a22644-46d2-7dc2-9ae9-0389eb794d91/`。

| 仓库副本 | 编辑目标 | 相邻参考 | 生成文件 |
| --- | --- | --- | --- |
| `source/look_up_breathe.png` | `look_up` | `look_up_in` | `exec-c9c33d97-92a1-406f-b02d-91b6db13c684.png` |
| `source/aha_in.png` | `look_up_in` | `aha` | `exec-2b157f51-3f98-41a9-8d3d-ffa0165681bc.png` |
| `source/nod_in.png` | `aha` | `smile_nod` | `exec-29277bbe-efc9-4af2-bc39-bd222a693984.png` |
| `source/nod_to_read.png` | `read_in` | `smile_nod` | `exec-ddcfc338-14e5-4b69-8b10-7937b40e44cc.png` |
| `source/read_down_shift.png` | `read_down` | `read_in` | `exec-3f90ae9a-8897-49be-9c2a-01a4138de69f.png` |
| `source/settle_in.png` | `read_in` | `P0` | `exec-c9b654cc-3576-4602-a007-8db24cbea0a7.png` |

<details>
<summary>入选稿提示词</summary>

每个请求以相同的段落开头，再接该姿势的指令。

```text
Use case: precise-object-edit. Return one complete pencil-painted animation cel, with the exact rectangular 617×497 composition and crop of image 1. Image 1 is the edit target; image 2 is the adjacent acting pose for continuity only. Keep the same wide aged orange hamster, cream cheeks, silvery orange forelock, warm coarse colored-pencil hatching, tiny pink nose, dark eyes without white sclera, single pink paw, same green-and-cream cap with brim pointing image-right. Precisely trace the button, cap crown, both ears and cheek perimeter of image 1, anchored at original coordinates. Move facial features coherently with the head, never shift pupils in isolation. Leave chalkboard texture, chalk lines, wormhole, book stacks, open navy book, book lettering, and camera exactly fixed. No effects, extra objects, smoothing, new marks, borders, or panels.
```

### `look_up_breathe`

```text
Micro-animation near-identical trace of image 1, far closer to image 1 than 2. Match every feature location and size except tip the head coherently up just enough so that the nose center moves from (381,240) to (382,238) and move the top of the pink paw from about (371,320) to (371,318), all in the 617×497 crop. Absolutely preserve existing upward gaze, small closed mouth, teeth expression and eyebrows. Keep every outer edge of cap, ears and cheeks pixel-aligned with image 1. The paws and face are essentially in the same place. No widening eyes or moving down.
```

### `aha_in`

```text
Draw a true midpoint between the two images. Moving from the intent frown toward happy discovery, soften and raise both eyebrows halfway toward image 2, open dark round eyes a little wider with the same pinpoint light, let the tiny mouth open halfway into a restrained delighted smile with original two front teeth. Head returns halfway to front, nose halfway leftward, single paw relaxes halfway down. Keep the editing target's silhouette anchors.
```

### `nod_in`

```text
Draw the happy halfway pose toward the closed-eye nod. Lower the whole face and nose halfway, soften the wide open laugh to a small happy smile showing teeth. Both eyes are happy, luminous dark shapes gently squeezed from BELOW by raised smiling cheeks. Make the lower eyelids subtly up-arched (arc like ∩) while the upper outline remains clearly rounded and high, showing several pixels of dark eyes and original pinpoint reflections and a joyful look. Never straight, flat or drooping upper lids, never sleepy. Lower visor halfway toward image 2, keep crown button, ears, and outer edges traced.
```

### `nod_to_read`

```text
Start from the open-eyed face in image 1 and preserve its two fully open round, tall dark oval eyes and their size/shape exactly, both with the same highlighted catchlights. Keep both relaxed rounded brows from image 1. Move the entire face, nose, mouth and single paw a few pixels UP toward image 2, halfway between the two, and give just a hint of image 2's warm upturned smile. The pawn is halfway between chin and book edge. The eyes stay completely open, gentle, round, and attentive like image 1, without any squint or furrow. Keep the original cap's button, crown silhouette and both ear contours exactly traced on image 1.
```

### `read_down_shift`

```text
Micro-animation near-identical trace of image 1; preserve image 1 pose, softness, scale, and every contour. The eyes stay fully open round black/brown. A tiny page scan toward image right: the nose center moves from approximately (351,354) to (353,354) at reference scale, both entire eyes and whisker roots move by the same rightward shift of only 2 pixels and the attached paw tip peeking above the book shifts right by 2 px. No raising the face, no head tilt, no altered highlight size, no shape or expression change. Precisely trace the outer ears, cheek perimeter and cap silhouette. Image 2 is merely continuity reference.
```

### `settle_in`

```text
Draw the true midpoint toward image 2: raise the face, nose and original paw halfway back to the chin-rest position, keep dark fully open round eyes, raise the visor halfway; ease the brows from both relaxed curves to just slightly gathered concentration halfway to the pose in image 2. Thin small thoughtful mouth with original teeth. Preserve the crown button, cap outer contour, ears and cheeks precisely.
```

</details>

## 配准、遮罩与验证

脚本沿用黑板纹理、虫洞和书封锚点的缩放和平移搜索。除 `read_down_shift` 配准为 `(0%, 0, +1)` 外，其余十一张为 `(0%, 0, 0)`。扫读帧把整张脸和小爪作为同一块彩绘向左校正 3 px、向下 2 px，逐渐过渡到周边原坐标，保留原件中的帽耳动作和黑板配准。原始绘图保留于 `source/`。

延续 `MaxFilter(17)` 外扩和 `GaussianBlur(2.5)` 羽化，把遮罩基础轮廓沿实际帽顶、双耳和脸颊补到黑板净空。增加邻近粉笔线硬保护，保留 Phase 5.1 的书页和两侧书堆硬遮挡。输出幅面再次用 P0 锁住固定区域，消除重采样跨边缘造成的差分。

- 以原生尺寸展开十二张合成姿势，对照已配准彩绘和 100% 不透明遮罩边界，检查帽钮、帽冠、两边耳廓及脸颊。可见轮廓没有 P0 残影或双边，仰看补帧的帽顶和远侧耳缘保持单一轮廓。`nod_in` 的上眼轮廓圆弧完整，眼睛从下方被笑起的苹果肌挤弯。
- 原生和输出尺寸下，所有姿势的遮罩外和硬保护区 RGB 差分为 0 像素。首尾帧分别与相应尺寸的 P0 逐像素一致。APNG 的 135 张解码画面逐帧匹配构建结果，每帧延时为 `1/30 s`，循环标记为 `0`。FFprobe 核实 MP4 为 534 × 485、30 fps、135 帧、4.500 秒。

## Chrome 实播对比

本地 Chrome 158.0.8127.36 在 534 × 485、DPR 1 下并排播放两个 APNG 约 12.12 秒。242 次双画面取样均分别与对应 APNG 姿势逐像素一致，前两轮均依序捕捉了六个新增姿势。对照取样画面，Phase 5.1 的皱眉闪回在 Phase 5.2 中已消失，笑眼接睁眼再低头更连贯。顿悟前的微张嘴和点头前的笑挤眼各占两帧，情绪变化连续。凝视和低头阅读中能看见小幅起伏，画面保持阅读停留的节拍。

## 复现

在本目录执行 `python3 build.py`，需要 Pillow 和支持 APNG、libx264 的 FFmpeg。脚本读取仓库原画和十二张 `source/` 原件，重建十四张原生关键帧、无损 APNG、MP4 和十四格对照图。对照图每格为 534 × 485。
