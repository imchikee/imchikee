# Phase 6.6 · Act 6 · Study biology.

## 叙事与实播

| 帧段 | 画面 |
| --- | --- |
| 000–047 | 原画起势。左眼紧眯，粉爪对黑色调焦旋钮做两次短促微调。 |
| 048–069 | 发现泡从 65% 体量弹至全尺寸。绿细胞、金色 DNA 和星芒先出现，随后仓鼠分两步退出目镜，松爪并笑开。 |
| 070–095 | 两只闭合的 `^^` 笑眼、露小门牙和粉舌的笑口、抬离旋钮的小粉爪同框。泡泡透出第二拍金光，再缩回墙前。 |
| 096–134 | 保持笑颜，帽与耳随头刚性下沉 3 个原生像素，再回到高光姿势。以 `joy_smile` 原画停在第 134 帧，衔接第七幕。 |

- 在 `534 × 485` 并排检查 [000 原画](keyframes/000-original.png)、[053 发现](keyframes/053-bubble_show.png)、[070 欢喜](keyframes/070-joy_smile.png)。圆泡里的绿细胞、金色螺旋和三颗星可辨。目镜与开心笑眼分开，闭眼弧无眼白或下眼袋。笑口集中在小鼻子下方，抬起的小粉爪与调焦旋钮之间留出清楚距离。
- Chrome 158.0.8127.36 在 DPR 1、`534 × 485` 下实播 APNG。68 张合成器截帧全部与 APNG 解码帧逐像素匹配，观察到 3 次从末段笑颜循环回 P0。第二、第三轮均抓到调焦、完整发现泡、两步反应、欢喜、泡泡收隐后的起伏和末姿。
- Chrome 同屏比较 [Phase 6.5](../phase6.5/preview.mp4) 与 [Phase 6.6](preview.mp4)。6.5 的笑眼靠着目镜、爪仍贴着机身。6.6 的停顿先给细胞发现留出一拍，再让仓鼠抬离目镜、亮出双眼和笑口、提起小爪，情绪转折在显示尺寸下清楚。泡泡收回后墙面便签恢复，笑容留在收尾。单独复播新版 MP4 时，Chrome 逐帧回调记录 135 帧，掉帧计数为 0，并在 `4.500 s` 结束。

## 配准、蒙版与输出

- P0 取自[老年分镜底板](../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png)的 `(965, 3, 1858, 842)`，原生 `893 × 839`。两张调焦稿沿用 6.5 全身原件和取景。四张欢喜稿用标题、书堆、墙画、DNA 海报、显微镜和玻璃做静态锚点，四张全帧配准均返回 `(0, 0, 0)`。再按各姿势做整帧整数像素对位，并在角色轮廓外扩羽化。用 P0 像素将整顶绿帽及双耳一起平移，欢喜高光位移 `(-10, -7)`，起伏位移 `(-10, -4)`。帽和双耳绘制区逐像素与同位移的 P0 匹配。
- 标题、原画书堆、右侧 DNA 海报和盆栽、显微镜原画可见机身、前景三支试管和木架、蜡烛和火焰、绿培养皿、红瓶、紫烧瓶及桌面均进固定区，原生和 APNG 显示尺寸下逐帧对 P0 为 0 RGB 差分。小爪移开后显露的窄金属边原来被爪遮住，以同一份静态画稿补齐，略有原画阴影与补画的明暗交界。目镜周围将眼镜轮廓与原画金属分开保护。泡泡与角色蒙版之外的背景保持 P0。
- 以 Python 网格确认目镜、帽耳、海报和便签的位置后，将泡泡放在目镜上方的便签窗内。按合成 Alpha 实测，完整和闪亮两幅的像素包围盒均为原生 `(542, 128, 666, 252)`，即 `124 × 124 px`，显示 `74 × 74 px`。起落幅为原生 `80 × 81 px`，显示 `48 × 48 px`。闪亮帧与完整帧共用轮廓和尖尾，仅在奶油色边内切换细胞和金色星芒画稿。便签在无泡泡的每帧逐像素恢复。
- [build.py](build.py) 用 Pillow 做整帧配准与两轨直接合成。禁用标识 `cv2`、`remap`、`OpticalFlow`、`addWeighted` 的源码扫描为零处。第 0 帧在两个尺寸下均逐像素等于 P0，第 134 帧为无泡泡的高光笑姿。
- [APNG](loop.png) 的 135 帧逐一解码并匹配合成 RGB，每帧精确 `1/30 s`，总长 `4.500 s`，`loop=0`。ffprobe 确认 [MP4](preview.mp4) 为 `534 × 485`、`30/1 fps`、135 帧、`4.500 s`。关键画面集中在 [总览](key-moments.jpg)。

## 入选的九张内置 ImageGen 原件

两张调焦原件沿用 Phase 6.5。每个链接均指向实际采用的原始 PNG。代码块保留实际调用提示词。

### [focus_1](source/focus_1.png)

原件 `exec-5cbfcaca-7e0b-4700-84f1-0acc5d15bdcf.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: illustration-story. Edit the attached exact cropped full-body animation cel of an elderly hamster studying biology in watercolor and colored pencil. Trace the same edge-to-edge framing, exact geometry, thin black circular glasses, white forehead fibers, cream cheeks, pink ears, and the entire rigid green cap. Keep the head against the ocular with the far eye fully hidden. Lock the silhouette, colors, and angles of all microscope parts and neighboring props. Keep the tiny pink paw and torso connected and avoid major position changes. Preserve pencil grain and original tooth scale. Lift only the topmost little pink fingertip just a few pixels up toward the adjacent side dial, so the paw gently regrips the microscope side below the round black knob. His head very subtly leans forward about two pixels, the hat rigidly following. Keep the visible eyelid in its original squint and the little mouth unchanged.
```

### [focus_2](source/focus_2.png)

原件 `exec-c73cb503-f252-4108-b259-e8c08ee8ba0d.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: illustration-story. Edit the attached exact cropped full-body animation cel of an elderly hamster studying biology in watercolor and colored pencil. Trace the same edge-to-edge framing, exact geometry, thin black circular glasses, white forehead fibers, cream cheeks, pink ears, and the entire rigid green cap. Keep the head against the ocular with the far eye fully hidden. Lock the silhouette, colors, and angles of all microscope parts and neighboring props. Keep the tiny pink paw and torso connected and avoid major position changes. Preserve pencil grain and original tooth scale. Show a very small downward pinch or nudge of a curled upper pink digit as he carefully fine-tunes the round black focus knob. Keep the small paw attached in the same vicinity, just on the lower-left edge of the knob and its silver housing, with the black dial still legible. Visible eyelid becomes a touch more tightly closed, tiny original mouth unchanged.
```

### [joy_in_1](source/joy_in_1.png)

原始文件 `exec-d70a2928-97c7-44ca-9dba-baad88d3e783.png`。

```text
Image 1 is the edit target, the final joyful full storybook animation cel. Image 2 is the look-into-the-microscope starting cel, for action reference only. Paint the first intermediate pose of the identical hamster and exact same scene in warm watercolor and colored pencil. Keep the composition and crop of image 1 precisely and hold the wall, text, books, glassware and microscope hardware fixed in image 1 coordinates. Keep both eyes completely closed, drawn in dark brown as small shallow smiling arches inside the fine round spectacles, absolutely no eyeballs, pupils or white glints. The mouth is closed with tiny lifted corners and two little front teeth, a much more subtle smile than in image 1. Compared to image 1, shift head, round glasses, nose and ears a small step down and right, about one third the distance back towards the starting pose, without scaling. Keep the lifted pink paw by the cheek, but lower it about halfway between the images. It has only just left the microscope knob. Full crop and original geometry everywhere else.
```

### [joy_in_2](source/joy_in_2.png)

原始文件 `exec-841cf7e3-ef49-438d-af3a-b99a9e9a1407.png`。

```text
Image 1 is the edit target. Image 2 is solely the expression and colored-pencil style reference, the previous scene with the same character. Make a full-bleed animation cel with the EXACT same composition, framing, size ratio, character identity and scene as Image 1. Keep the title, wall paper and graphics, entire book stack, DNA poster, plant, microscope including eyepiece and knob, and all laboratory glassware in their exact spots. Change only hamster performance. Preserve aged cinnamon-and-gray fur, little round thin black wire spectacles, exact hat shape and orientation and exact ear shapes. Render tactile directional pencil strokes with paper grain matching Image 1. When the character pulls back from the fixed eyepiece, the eyeglasses must move with the face, the eyepiece stays fixed, no old spectacle rim left around it. Reconstruct the clear silver microscope arm where the original pink paw leaves it. The muzzle stays small and cute. Eyes have zero whites. Keep cheeks, body and head size consistent and avoid exaggeration, distortion, ghosts or double contours. Draw the halfway happy reaction: cap and head translate about 8 pixels up and left in the 893 by 839 target, the face subtly turns toward the viewer so the right spectacle lens clears the eyepiece. Move the nose and both glasses about 32 pixels left in the original image coordinates to uncover the second eye. The two eyes clearly curve upward like ^^, two warm dark arches within wire glasses. The small mouth opens halfway with a glimpse of teeth and tongue. The pink paw starts to lift away from the knob toward the cheek; clear gray microscope arm. Preserve the same character shape and composition.
```

### [joy_smile](source/joy_smile.png)

采用原始文件 `exec-8f10034a-cf51-44e4-b84a-2b42e9585da7.png`，由稿件 `exec-de990dbf-f3be-495b-985d-35943936a347.png` 继续修改。先生成完整姿势，再调整眉弧和笑口。

```text
Image 1 is the edit target. Image 2 is solely the expression and colored-pencil style reference, the previous scene with the same character. Make a full-bleed animation cel with the EXACT same composition, framing, size ratio, character identity and scene as Image 1. Keep the title, wall paper and graphics, entire book stack, DNA poster, plant, microscope including eyepiece and knob, and all laboratory glassware in their exact spots. Change only hamster performance. Preserve aged cinnamon-and-gray fur, little round thin black wire spectacles, exact hat shape and orientation and exact ear shapes. Render tactile directional pencil strokes with paper grain matching Image 1. When the character pulls back from the fixed eyepiece, the eyeglasses must move with the face, the eyepiece stays fixed, no old spectacle rim left around it. Reconstruct the clear silver microscope arm where the original pink paw leaves it. The muzzle stays small and cute. Eyes have zero whites. Keep cheeks, body and head size consistent and avoid exaggeration, distortion, ghosts or double contours. Draw the held payoff pose. Head, entire cap and ears lift as a rigid unit about 12 pixels diagonally up-left at target size. Within the head, rotate the muzzle subtly left toward the camera to set the nose near (494,430), left glasses center near (427,412) and right glasses center near (539,405) as measured on the 893x839 original image. These are far enough from the original black ocular around (592,437) for both eyes to be fully visible. Draw an unmistakable joyful pair of thick rich-brown closed upward arcs, like ^^ behind fine wire circular glasses, no eyes open. Add warm pink blush and a tiny, clearly open, tall compact happy mouth with a little tongue and incisors like Image 2, below the small pink nose. Raise the near pink paw in a little celebratory fist at the lower cheek, around (487,533), clearly to the left of and above its original spot and well clear of the metal. Keep the right fluffy cheek in place next to the microscope.
```


```text
Edit this exact full scene colored-pencil animation frame, keep the current framing and ALL positions and contours unchanged. Draw only two soft short warm dark-brown eyebrows a short distance above the upper arcs of the round glasses, relaxing them into small lifted arches. They should sit close to the glasses, with a strand of warm fur between them and the lens arcs. Preserve both closed happy eyes, exact cap, ears and glasses, the same pink paw, pink nose and the entire clear gap from the eyepiece. Keep the small open happy mouth and tiny incisors and pink tongue, shortening the dark open part of the mouth ever so slightly so it feels delicate. Trace every other line of this original exact cel. Output the full image edge-to-edge.
```

### [joy_breathe](source/joy_breathe.png)

采用原始文件 `exec-30209bca-7337-4d56-bb3b-513ae7559afc.png`，由稿件 `exec-96fa37cc-2909-465a-a3e4-d64a7118da62.png` 继续修改。先生成完整姿势，再调整眉弧和笑口。

```text
Carefully trace this exact full joyful cel into the next beat of a colored-pencil storybook animation. Keep the same framing, same wire glasses, exact two closed ^^ arched smiling eyes, same open little mouth with tiny front incisors and tongue, same fur and blush, same exact raised pink paw in the same location. Hold the shapes and relative locations of the face, glasses, cap, cheeks and ears. Nudge the whole head straight down by only 4 pixels on this 1294 pixel wide source image, as though breathing, then stop. Keep all background and microscope outlines and placements exact. Keep clear separation between the two glasses and the eyepiece tube. No new elements, no exaggeration, no crop shifts.
```


```text
Edit this exact full scene colored-pencil animation frame, keep the current framing and ALL positions and contours unchanged. Draw only two soft short warm dark-brown eyebrows a short distance above the upper arcs of the round glasses, relaxing them into small lifted arches. They should sit close to the glasses, with a strand of warm fur between them and the lens arcs. Preserve both closed happy eyes, exact cap, ears and glasses, the same pink paw, pink nose and the entire clear gap from the eyepiece. Keep the small open happy mouth and tiny incisors and pink tongue, shortening the dark open part of the mouth ever so slightly so it feels delicate. Trace every other line of this original exact cel. Output the full image edge-to-edge.
```

### [bubble_in](source/bubble_in.png)

原始文件 `exec-fc28ca8b-a14f-43b6-8244-c24d42283d8a.png`。

```text
Edit this isolated transparent colored-pencil storybook discovery bubble as the first pop cel. Copy the exact shape of the roughly circular dark-brown pencil outline and the small lower-left attached tail. Copy the same recognizable green cell with gold DNA on creamy paper, the same composition with only shorter, more subtle and fewer gold rays and slightly quieter green highlights. Preserve tactile pigment and an opaque interior. The exterior background is true transparency. Single cel with generous transparent space around all sides, no shadows, no text. The build scales this drawing down to 65 percent.
```

### [bubble_show](source/bubble_show.png)

原始文件 `exec-d44a5534-cf3b-4845-83e2-d55c891f4b5f.png`。

```text
Use the warm colored pencil storybook physics panel as a style reference only. Generate one isolated, fully opaque interior, roughly circular comic microscope discovery bubble on a truly transparent background, a single painted foreground animation cel that will be scaled to 122 pixels across. Draw a dark chocolate-brown thick tactile contour, with a short elegant tiny pointed tail protruding at its lower left, warm light creamy watercolor paper inside. Fill most of the interior with ONE clearly identifiable vivid fresh spring-green oval microscope cell with a bold rich green organic membrane, a small golden stylized DNA double helix in its nucleus and three clearly visible warm yellow four-point stars within the bubble showing regeneration. Crisp readable silhouette, warm gold against leaf green, children’s picture-book colored pencil strokes and watercolor, distinctly hand drawn. The circle should be full and close to square, centered, isolated with generous transparent margin, no text, no shadows or diffuse glow outside and no background illustration.
```

### [bubble_sparkle](source/bubble_sparkle.png)

原始文件 `exec-dd9b2d84-954c-431c-a854-e1e0576f6715.png`。

```text
Edit this isolated transparent colored-pencil storybook discovery bubble as a subtle sparkle cel. Pixel-trace the exact circular outline and the attached tiny lower-left tail in the same position. Trace the exact same fresh green oval cell and golden DNA in the same positions, and the exact same cream paper texture. Change only the three warm-gold stars within the bubble: slightly brighter centers and rays slightly longer, plus a subtle light touch on the existing gold helix. No outline movement, no decorations outside. Keep the interior opaque and the exterior true transparency. Single ink and colored-pencil cel, no shadow, no text.
```
