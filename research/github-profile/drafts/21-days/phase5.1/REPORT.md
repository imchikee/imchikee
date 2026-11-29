# Phase 5.1 · Study physics.

第五幕动作原型。工作基线为 `work/profile-development` 的 `14b2d0f5979d0f8b52a103ee95170b59c97b5a26`。视觉验收待用户确认。

## 原画与取景

`P0` 来自双格高清原画 `hamster-aged-panels-v2.png` 左格，沿用 `story.js` 的第 5 幕 `aged: true`、`viewBox="17 2 934 841"` 和 4.5 秒。画面上方是标题，虫洞和方程在仓鼠背后的黑板上。两侧书堆及桌面将视线引向前景的《QUANTUM GRAVITY》，书页边挡住角色下部。

关键帧保留原生 934 × 841。按 `xMidYMin slice` 缩放到 534 × 485，以原画高度填满画面，水平方向居中裁去两侧各约 3.606 原生像素。

## 动作节奏

| 帧（含首尾） | 姿势 | 动作 |
| --- | --- | --- |
| 000–013 | `P0` | 原画扶腮定格 |
| 014–017 | `P_look_up_in` | 朝右上方抬头 |
| 018–047 | `P_look_up` | 凝视黑板上的虫洞 |
| 048–051 | `P_look_up_in` | 从抬头位回转 |
| 052–065 | `P_aha` | 挑眉、睁眼、惊喜张嘴 |
| 066–071 | `P_smile_nod` | 弯月笑眼轻点，共六帧 |
| 072–077 | `P0` | 睁眼短停 |
| 078–081 | `P_read_in` | 开始低头，小爪下移 |
| 082–115 | `P_read_down` | 低头对照书页 |
| 116–119 | `P_read_in` | 抬头归位 |
| 120–134 | `P0` | 原画定格，与下一轮连成一拍 |

六种姿势均为内置 ImageGen 的 `precise-object-edit` 整体重绘。同一时刻从一个姿势读取角色像素，帧间直接切换。

## 配准与遮罩

ImageGen 编辑目标为原画裁区内 `(209, 157, 826, 654)` 的 617 × 497 局部。构建脚本用黑板纹理、虫洞线框及两处书封的固定边缘比对缩放和平移，按最佳配准将整体重绘叠回原生坐标。六张原件缩放至编辑区域后，最佳额外缩放和平移均为零。

蒙版在原画仓鼠轮廓外沿纯黑板净空区适度外扩 8 px（`MaxFilter(17)`）并做 2.5 px 羽化，使角色低头、抬头时整顶绿帽、帽顶小扣和双耳保持 100% 不透明，彻底消除初版因内收蒙版与帽顶渐变（`y=241..263`）叠加 `P0` 轮廓导致的帽顶/耳缘虚影。同时移除 `look_up` 远侧耳缘的额外叠加衰减。《QUANTUM GRAVITY》书页上缘、硬壳和两侧书堆使用硬遮挡，外扩蒙版之外的标题、粉笔公式、虫洞与桌面全部锁定 `P0`。在最终取景中再次用静态原画锁定遮罩外像素，排除重采样滤波跨越边界造成的差分。

## ImageGen 原件与提示词

下表记录最终采用的 1398 × 1125 原件。`source/` 中是生成文件的逐字节副本，生成目录为 `~/.codex/generated_images/01a222be-a742-7853-8b24-2f62169d3cfc/`。

| 仓库副本 | 原始文件名 |
| --- | --- |
| `source/look_up_in.png` | `exec-09214fa3-5091-4b5e-8a9d-b4dda5327d2f.png` |
| `source/look_up.png` | `exec-77bdf63b-ef37-41af-8ea1-f436a24a6e2e.png` |
| `source/aha.png` | `exec-233a033f-98d3-4b41-8479-7d5aaa3ae3b2.png` |
| `source/smile_nod.png` | `exec-ee533571-8db4-4eca-86f5-5e158dfcc0d8.png` |
| `source/read_in.png` | `exec-3bdf57b3-42ef-47c9-93b8-818130ee5573.png` |
| `source/read_down.png` | `exec-6702fec1-b8df-405e-a961-4053d3732429.png` |

除 `P_read_down` 以低头过渡原件作第二张表情参考外，第二张参考均为完整 P0。第一张都是同一个 617 × 497 的原画局部。

<details>
<summary>六条最终提示词</summary>

### P_look_up_in

```text
Use case: precise-object-edit. Image 1 is the exact local animation crop that you must edit and return. Image 2 is the full storyboard panel for context only. Draw exactly ONE complete pose, using the framing, scale and composition of image 1. Edit only the original round, slightly older orange hamster. Keep its very wide fuzzy cheeks, lightly silvered forelock, original orange/cream colors and small central pink nose, dark brown/black oval eyes with small catchlights and no white sclera, and exactly one small pink paw at the chin. The same green-and-cream baseball cap's bill always extends to screen-right. Coordinate the head, caps, both ears, brows, eyes, nose, mouth, cheeks, whiskers and chin paw as one three-dimensional pose. Preserve almost exactly the original outer silhouette, especially width of the cheeks and size of the ears; keep the book overlap and fur drawn all the way down to the book. Warm coarse colored-pencil strokes and original paper grain, no digital smoothing. Preserve all static anchors in the crop, including blackboard, chalk lines, stack edges and the open navy book, keeping original marks, coordinates and crop boundaries. No new limbs, props, graphic marks, lighting changes or camera changes. The board is behind and the open book is in front. Pose: the hamster begins looking at the wormhole above and to image-right. Lift the whole face a little as the head rises and turns approximately 3 degrees, nose roughly 5 pixels higher and 3 pixels right at the scale of image 1. Eyes still naturally wide open and brows focused. The original little pink paw follows the chin by the same small amount. Keep the tiny original mouth and teeth.
```

### P_look_up

```text
Use case: precise-object-edit. Image 1 is the exact 617×497 animation crop to edit and image 2 is context only. Return one exact-framing complete copy of image 1 with a subtle hand-drawn key pose of the same hamster looking up and right at the wormhole. Preserve outer head silhouette with BOTH pink EARS precisely OVER the original right and left ear areas (centers approximately x145,y165 and x418,y130 in the first crop) and SAME original ear shapes and sizes, as if traced. The green cap crown outer contour and top button at x269,y58 stay in their exact original positions. Tip only its right-facing visor upward very slightly, keeping its junction to the crown and the ear physically coherent. Tip the entire expressive face gently upward and right: move nose about 20 native crop pixels up and 17 right from its original position at (361,283), chin up with the existing pink paw, ears stay anchored to outer contour, cheeks and whiskers turn, big dark oval eyes open and directed up and right without white sclera, brows gently furrowed. Original tiny teeth. Keep wide fluffy cream cheeks, lightly silvered forehead, warm natural paper and coarse colored-pencil hatching. Copy the blackboard, chalk lines, book, all margins and crop placement exactly. One single pose, same warm colors, ordinary small movement, no new objects or smooth digital effects.
```

### P_aha

```text
Use case: precise-object-edit. Image 1 is the exact local animation crop that you must edit and return. Image 2 is the full storyboard panel for context only. Draw exactly ONE complete pose, using the framing, scale and composition of image 1. Edit only the original round, slightly older orange hamster. Keep its very wide fuzzy cheeks, lightly silvered forelock, original orange/cream colors and small central pink nose, dark brown/black oval eyes with small catchlights and no white sclera, and exactly one small pink paw at the chin. The same green-and-cream baseball cap's bill always extends to screen-right. Coordinate the head, caps, both ears, brows, eyes, nose, mouth, cheeks, whiskers and chin paw as one three-dimensional pose. Preserve almost exactly the original outer silhouette, especially width of the cheeks and size of the ears; keep the book overlap and fur drawn all the way down to the book. Warm coarse colored-pencil strokes and original paper grain, no digital smoothing. Preserve all static anchors in the crop, including blackboard, chalk lines, stack edges and the open navy book, keeping original marks, coordinates and crop boundaries. No new limbs, props, graphic marks, lighting changes or camera changes. The board is behind and the open book is in front. Pose: a small unmistakable eureka expression as the hamster straightens its head very slightly from its upward look. Both brows lift as two round dark eyes open wider and sparkle with original small catchlights. Pink nose retained and small mouth opens into a surprised joyful smile, with the little front teeth. Original single chin paw loosens slightly but remains directly beneath the chin. Preserve generous original cheek width and comparable size of each ear. Excitement is in the expression and tiny lift, not a large squash or stretch.
```

### P_smile_nod

```text
Use case: precise-object-edit. Edit image 1 only, one single full original crop, image 2 is context. Render one animation frame of the original slightly older hamster. Color pencils, same round wide cream cheeks, silvery fur under cap, same small nose, muzzle/whiskers, connected pink chin paw and green cap visor pointing to the right. Coordinate every facial feature, paw, ears, and hat as a complete dimensional recolored pencil drawing without changing their identities. Critical: closely trace the outer hat silhouette, crown, tiny green top button at (269,58) in the 617×497 crop, and both ear outlines in the EXACT original positions to avoid a visible doubled dark outline on the locked blackboard. Match the original overall size and shape of cheeks. Keep framing and leave book, board and side stacks precisely in place. The hamster gives a tiny pleased nod. Lower its entire face by 5 pixels, nod its cap only at the brim with the crown and button anchored. Both eyes completely closed in delicate upward-curved smile arcs, a warm small restrained smile with teeth, original mild brow. Draw warm continuous textured fur filling the old eye regions. Keep the small pink paw at the chin, just above the book in the original position.
```

### P_read_in

```text
Use case: precise-object-edit. Image 1 is the exact 617×497 animation crop to edit, and image 2 is only context. Return one single complete copy of image 1 with a tiny hand-drawn pose change, same pencils, grain, proportions and camera. The original older orange hamster is just beginning to look down to the open book. The button on the green hat stays exactly at original coordinates (269,58) in the 617×497 crop. Trace the whole outer SILHOUETTE precisely, including cap crown outer edge and ear outlines, no lateral offset. Move only a tiny amount in perspective: the bill dips about 3 pixels and remains to the right, the entire face looks down sympathetically, with the nose 5 pixels lower and both dark open oval eyes maintaining original shape, size and glints. Friendly relaxed focused brows, gently moving cheeks, whiskers and original tiny mouth; the small pink chin paw starts to slide lower 4 pixels with the face, remaining above the book edge. Complete all features in the one pose. Soft warm colored pencil and mild gray forelock. Keep blackboard, book edges and crop static. No white sclera, flattened upper eyelids, angry expression, broad changes, or new objects.
```

### P_read_down

```text
Use case: precise-object-edit. Image 1 is the exact local crop to edit and return. Image 2 is the just-starting-to-read pose for expression continuity only. Produce the end pose for the original round orange hamster reading the book right under its nose. Keep the outer edge like a near-perfect trace of image 1, including crown, button, ears, cheeks and visible book. The cap brim inclines down slightly and stays pointed right. Move nose and both entirely open original-shaped oval black eyes around 13 pixels lower at 617×497 crop scale and turn them as one structure with the cheeks and muzzle toward the book. Nose and eye spacing like the original. Match the charming gentle mood of image 2, with small softly arched brows and a tiny thoughtful mouth. Both eyes retain their original open dark oval shape and one white catchlight each, no sclera, with no heavy angry brows or slanted narrowed eyelids. Only one original small chin paw lowers so the tips of the curled digits show behind the original book edge. A slightly silvery forelock and lots of warm fur hatch strokes, as original. Same layout and positioning of the chalk marks and books. Single whole original crop, no panels, no effects, no text changes, no camera motion.
```

</details>


## 自检结果

- 将每张候选原件与 P0、配准后的 534 × 485 画面同屏对照。淘汰了帽冠错位或远侧耳廓出现双边的候选，以及低头时眼形偏窄、眉眼过紧的候选。最终低头姿势保留完整睁眼，笑眼姿势直接全闭六帧。帽檐始终朝右，低头时小爪由书页上缘遮住，只露出指尖。
- 原生及输出尺寸下，所有关键姿势的遮罩外和硬保护区 RGB 差分均为 0 像素。第 0、134 帧在原生和输出尺寸下都分别与对应的 P0 逐像素一致。APNG 的 135 个解码帧逐帧匹配构建画面，每帧延时 `1/30 s`，`loop=0`。FFprobe 确认 MP4 为 534 × 485、30 fps、135 帧、4.500 秒。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播 11.036 秒。156 张截图均逐像素匹配 APNG 中的一个姿势，两轮完整保留抬头、凝视、顿悟、笑眼、低头核对和复位。查看两轮的浏览器截图，动作顺序可读，书页遮挡和前景稳定。
- 2026-11-29 针对用户指出的动作虚影（`082 | read_down` 帽顶与耳缘露出半透明 `P0` 轮廓）修正 `build.py` 蒙版策略：去掉内收 `MinFilter`、帽顶垂直渐变和远侧耳缘衰减，改为在纯黑板净空外扩 8 px 的不透明蒙版重导。复核 `082-read_down.png`、`018-look_up.png` 与完整 `key-moments.jpg`，帽顶、双耳与脸颊轮廓清晰锐利、虚影完全消除，135 帧 APNG 与 `P0` 首尾校验全部通过。

## 复现

在本目录运行 `python3 build.py`，需要 Pillow 和带 APNG、libx264 的 FFmpeg。脚本从仓库原画和 `source/` 重建八张原生关键帧、APNG、MP4 和对照图。对照图的每格画面均为 534 × 485。
