# Phase 6.2 · Study biology.

基线为 `work/profile-development` 的 `b0198b5c8955b07cfa4336dc47c79a5b47dd9502`。本阶段回应 6.1 的反馈「也是动作比较僵硬，而且低头的时候帽子也有点变形了」。这是独立动画候选，视觉验收待用户确认。

## 绿帽、耳缘与固定道具

- `P0` 使用原画 `hamster-aged-panels-v2.png` 的右格（`965 3 893 839`）。统一按 `xMidYMin slice` 输出 534 × 485。首帧和原画分别在原生及显示尺寸逐像素相同。
- 对照旧 `eureka` 和 `eureka_smile` 原件时，帽冠宽度和帽檐曲线与 P0 有可见差异。两张均通过内置 ImageGen 重绘。合成采用 P0 的帽顶小扣、绿帽冠、米白前片、帽檐和双耳，使用一次统一的平移与旋转。帽冠与耳部所在区域的比例恒为 1，颈肩下方才逐渐回到静止身体。重绘原件补充眼镜、表情、爪尖和露出的背景。
- 从原画轮廓与各姿势极值求并集，沿墙面外扩 `MaxFilter(15)` 后羽化 `GaussianBlur(2.5)`。移动轮廓露出的窄背景带使用局部补底，右边腮部用 `lift_in_2` 露出的墙面作底。标题、书堆、挂画、DNA 海报及盆栽、目镜、旋钮和显微镜机身、试管架、蜡烛、烧瓶、培养皿从 P0 硬锁；缩放后恢复固定像素。
- 调焦画面只在固定旋钮外替换上指尖。一圈很窄的 P0 边缘衔接原画目镜，近目镜姿势保留原画接触阴影。离开目镜后远镜片下缘仍保留正常的前景遮挡，惊喜和笑眼的双眼表情可见。

## 135 帧时间轴

每行首帧取完整关键姿势。各段末端使用最多 2–6 帧的表情运动补间，呼吸往返各用 10 帧。补间的帽耳与头部刚性跟随同一缓动参数，表情使用局部双向光流补间。第 134 帧等于开心的收尾姿势。APNG 的 `loop=0` 令播放器在片段结束后从第 0 帧重播，每次播放内部均单程收尾。

| 帧（含首尾） | 主姿势 | 动作 |
| --- | --- | --- |
| 000–009 | `original` | 原画开场，末尾起势 |
| 010–012 | `focus_in` | 小幅靠近 |
| 013–023 | `focus` | 专注观察 |
| 024–035 | `focus_turn` | 爪尖轻旋，头和眉微动 |
| 036–041 | `focus` | 停稳看清 |
| 042–044 | `focus_in` | 放松调焦姿势 |
| 045–047 | `original` | 短暂经过原位 |
| 048–050 | `lift_in_1` | 开始撤离目镜，近眼初睁 |
| 051–053 | `lift_in_2` | 继续抬头，远眼露出 |
| 054–068 | `eureka` | 双眼睁大，惊喜张嘴 |
| 069–071 | `eureka_nod_in` | 笑肌提起，明亮瞳孔仍可见 |
| 072–080 | `eureka_smile` | 双眼弯月，满意轻点 |
| 081–083 | `eureka_nod_in` | 重新睁眼 |
| 084–100 | `eureka_proud` | 欣喜端详 |
| 101–118 | `eureka_proud_breathe` | 头肩轻微起伏后回落 |
| 119–134 | `eureka_proud` | 笑着停住，接第 7 幕 |

## 自检

- 将 000、013、024、054、084 帧并排放大，另查看十张姿势的帽顶和耳缘。帽钮、冠高、前片比例及帽檐弧度稳定，帽耳外轮廓未见拉伸或重影。放大查看调焦爪、目镜和旋钮，指尖在旋钮侧轻移，目镜与机身边缘保持原位。
- Chrome 158.0.8127.36 本地实播两版 APNG，各为 534 × 485 CSS 像素、DPR 1。连续采样 13.953 秒，69 对截图逐像素匹配各自的解码帧，覆盖旧版 6 种画面和新版 37 种画面。并排检查靠近、两步抬头、睁眼到弯月、呼吸和收尾。新版抬头和笑眼过渡更连贯，弯月过渡由笑肌上提带动，片尾保持亮眼微笑。解码总计有 65 种不同画面（6.1 有 6 种），最长连续静止由 28 帧缩短至 16 帧。
- 原生关键帧均为 893 × 839。逐帧核对所有固定区，RGB 差分为 0 像素。APNG 逐帧解码与输出匹配，135 帧均为 `1/30 s`，`loop=0`。FFprobe 确认 MP4 为 534 × 485、30 fps、135 帧、4.500 s。

## ImageGen 原件与提示词

`source/` 保留十张内置 ImageGen `precise-object-edit` 原件的逐字节副本。生成目录为 `~/.codex/generated_images/01a22694-10f7-7cc1-a619-16fcd9606918/`。七张姿势使用 P0 的 `(218, 178, 787, 695)` 原生裁区。调焦微动使用 `focus` 为参考，欢笑过渡依次使用 `eureka` 和 `eureka_smile`，结尾呼吸使用 `eureka_proud`。

| 仓库原件 | 生成文件 |
| --- | --- |
| [focus_in.png](source/focus_in.png) | `exec-b1da7ab0-89ec-4ca0-9e59-1e2d4b8fbd83.png` |
| [focus.png](source/focus.png) | `exec-57b4b506-9c10-40ff-88a1-a1e385ced451.png` |
| [focus_turn.png](source/focus_turn.png) | `exec-a4eb4459-898e-4b48-9066-4ddc3fccce08.png` |
| [lift_in_1.png](source/lift_in_1.png) | `exec-456954a2-8933-40ac-943b-90f201e01a28.png` |
| [lift_in_2.png](source/lift_in_2.png) | `exec-469d7db9-ccdd-4498-9dea-a2ca3eab4506.png` |
| [eureka.png](source/eureka.png) | `exec-3037f856-dcb4-4db3-ad66-43594b2e0a67.png` |
| [eureka_nod_in.png](source/eureka_nod_in.png) | `exec-5851b25c-4126-42ae-a925-0d4445f446bc.png` |
| [eureka_smile.png](source/eureka_smile.png) | `exec-21eaf071-c073-42ae-80cc-b23b1b4d7c1c.png` |
| [eureka_proud.png](source/eureka_proud.png) | `exec-68c3ce63-dfc3-413a-9cd7-024d2926d86c.png` |
| [eureka_proud_breathe.png](source/eureka_proud_breathe.png) | `exec-36344d63-8741-4e5f-be36-ce7118a75d61.png` |

<details>
<summary>十张姿势的完整提示词</summary>

### focus_in

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Lean the cap, ears, face and glasses about 2 px right and 3 px down toward the eyepiece as a unit. Keep the near eye squint and far eye covered. The upper pink fingertip starts to curl toward the focusing knob, lower fingers steady.
```

### focus

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Lean the cap, ears, face and glasses about 4 px right and 6 px down toward the eyepiece as a unit, with only a tiny pitch. Keep the near eye in a tight concentrating squint and far eye covered. The pink paw gently grasps the focusing knob along its left edge. Keep that black knob and the black eyepiece crisp and fixed.
```

### focus_turn

```text
Use case: precise-object-edit. Image 1 is the approved focus geometry to edit. Return exactly one same-framing warm colored-pencil animation cel. Keep the green cap (button, crown, cream front panel and bill), ears, thin round glasses, and head as a single rigid assembly. Shift the head and cap about 2 pixels further down at the scale of a 569×517 crop. Keep the same brown squint and move the near eyebrow a tiny amount in concentrated anticipation. Gently curl the top pink digit into the left edge of the black focusing knob, like giving the knob a precise tiny twist. Keep the knob, scope, props and background exactly fixed, no outline doubling. Preserve the gray powdering of elderly fur, original hatching and same paw size and wrist.
```

### lift_in_1

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Move the cap, ears, face and glasses as one unit about 5 px left and 6 px up, only the first third of drawing away from the eyepiece. The near eyelid first relaxes, giving a small dark oval; only a sliver of the far eye shows above the eyepiece. The mouth first hints at a small surprised smile. Keep the paw resting in the original spot.
```

### lift_in_2

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Move the cap, ears, face and glasses as one unit about 10 px left and 12 px up, about two thirds of drawing away from the eyepiece. The near eye is almost completely open, the far eye becomes visible above the eyepiece and the original small mouth parts slightly in delighted discovery. Keep the paw resting in the original spot.
```

### eureka

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Move the cap, ears, face and glasses as one unit about 15 px left and 18 px up as this elderly hamster discovers a result. The eyes behind the thin spectacles are both fully open, deep brown with tiny warm highlights, and the mouth opens into a delighted smile with the original small teeth. Keep the paw resting in its original position. The face shape and gray fur are the same as the base.
```

### eureka_nod_in

```text
Use case: precise-object-edit. Return one complete same-size colored-pencil storybook animation cel. Match the exact frame, wall, books, glassware, black microscope, colored-pencil hatching, old silver-gray fur, thin round glasses, and pink ears. Preserve all cap dimensions, button, cream front panel, crown contour and green bill as one physical object together with both ears. Image 1 is the starting delighted pose, image 2 is the joyful crescent-eye target. Make exactly one warm in-between cel, keeping precisely the same head position, hat dimensions, ears, glasses, and paw as image 1. The lower eyelids curve strongly upward as the smiling cheeks rise, making both bright open eyes into small joyful crescents with a glint of dark pupil still above the lifted, rounded lower lid. Avoid flat or drooping lids and any sleepy look. Change the wide open gasp to a small open delighted grin with two teeth.
```

### eureka_smile

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Move the cap, ears, face and glasses as one unit about 15 px left and 16 px up away from the eyepiece. The elderly hamster makes a tiny happy nod and both eyes smile as two clean upward arcs ^^ behind both of the original round glasses. The cheeks lift with the grin and the mouth is shaped into a warmly satisfied smile with the small teeth. Keep the paw resting in its original position.
```

### eureka_proud

```text
Use case: precise-object-edit. Edit image 1, a 569×517 animation crop, returning the same crop and exact camera as one complete warm colored-pencil storybook cel. Image 1 is the geometry and identity master. Preserve all books, background, microscope/eyepiece/knob, candle, and glassware in precisely the same places. Match the elderly gray-white fur, pale round cheeks, pink ears, fine round black eyeglasses, teeth, paper grain, and warm pencil strokes. Treat the entire green baseball cap and both ears as rigid with the head. Shift and subtly pitch the complete cap including button, green crown, cream front panel, seams and curved green bill together, with the exact same pixel dimensions and profiles as the reference, never stretching, tilting any component independently, or pinning the button. Show one clean silhouette and redraw the exposed wall cleanly. Keep stroke placement and color as close to the base as possible. Make only the following small changes. Move the cap, ears, face and glasses as one unit about 15 px left and 17 px up away from the eyepiece. The elderly scientist admires the result with bright fully open soft, delighted eyes and gently lifted lower lids, and an unmistakably upturned warm, proud smile with small teeth, slightly more settled than an open-mouthed gasp. The paw lightly rests on the side of the microscope.
```

### eureka_proud_breathe

```text
Use case: precise-object-edit. Return one complete same-size colored-pencil storybook animation cel. Match the exact frame, wall, books, glassware, black microscope, colored-pencil hatching, old silver-gray fur, thin round glasses, and pink ears. Preserve all cap dimensions, button, cream front panel, crown contour and green bill as one physical object together with both ears. Image 1 is the final proud pose. Keep the exact bright eyes, warm confident smile and paw placement. Shift the entire cap, both ears, face and glasses up just 2–3 pixels at the 569×517 scale as the shoulder subtly rises in a soft happy breath. Preserve wrinkles, outline and everything else.
```

</details>

## 复现

在本目录运行 `python3 build.py`。需要 Pillow、NumPy、OpenCV 以及带 APNG 和 libx264 支持的 FFmpeg。脚本生成 12 张原生关键帧、[无损 APNG](loop.png)、[MP4](preview.mp4) 和 [534 × 485 关键画面对照](key-moments.jpg)。
