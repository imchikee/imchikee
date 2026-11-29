# Phase 6.5 · Act 6 · Study biology.

第六幕承接第五幕的物理顿悟，转入暖烛光下对衰老与细胞再生的长年钻研。老仓鼠轻抬小爪、两次确认焦距，停下来辨清目镜里的变化，再露出一丝欣慰的浅笑。烛火在前景小幅摇曳。试管、培养皿和紫烧瓶里原有的水彩气泡浮升，微笑后略加快，为第七幕的药剂作铺垫。

| 轨道 | 帧段与画面 |
| --- | --- |
| 角色 | 000–011 沿用 P0。012–052 抬爪并两次微调。053–061 回原姿势停顿。062–066 右眉放松，嘴角初扬。067–086 浅笑，087–108 带着同样的笑容轻轻一沉，109–134 回到欣慰浅笑。 |
| 烛火 | 006 起以 6–7 帧为一拍，按原火焰、稍左、原火焰、稍右轮换。 |
| 实验台 | 008 起以 10 帧为一拍，在原画和两张气泡相态间循环。066 起延续相序，改为每 7 帧一拍。 |

## 画面与 Chrome 实播

- 放大并排核对 [000 原画](keyframes/000-original.png)、[067 浅笑](keyframes/067-smile_calm.png) 与 [087 呼吸](keyframes/087-smile_breathe.png)。左眼在圆镜片内收成一道闭眼笑弧，右眉松成短弧，小粉鼻下是紧凑的 `ω` 笑口和一点小门牙。右眼始终藏在目镜后，未见眼白、黑筒与眼球重叠、宽嘴或角色边缘的双重轮廓。绿帽的原画像素随头刚性移动。
- 在 Chrome 158 以 `534 × 485` 并排实播 [Phase 6.4](../phase6.4/preview.mp4) 和 [Phase 6.5 MP4](preview.mp4)，两段均播至 `4.500 s`，各显示 135 帧，浏览器报告掉帧 0。新版的突破仍在目镜前发生，爪子轻抬调焦、短暂停顿、浅笑和轻呼吸都能辨认。手绘姿势切换时可见细微的笔触变化。
- 同一尺寸下实播 [APNG](loop.png)，核对了开场、调焦、浅笑、呼吸、收尾及第二圈。13 张浏览器截帧均与 APNG 解码画面逐像素一致。放大实播画面发现烛火的左右变化主要集中在火尖，整体亮度变化轻微。试剂气泡在原有色块里细微浮动，拱形玻璃线、白色反光与木架边缘保持稳定。后段加快的气泡节拍比烛火更容易辨认。

## 配准、蒙版与无损规格

- P0 取自[老年分镜底板](../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png)，左上角为 `(965, 3)`，裁切尺寸为 `893 × 839`。角色五张全身稿以 P0 的 `(218, 178, 787, 695)` 取景。火苗参考为 `(438, 605, 498, 680)`，实验台参考为 `(193, 617, 893, 839)`。
- [build.py](build.py) 将每张完整供体直接缩放和平移到原生画布。角色蒙版在全身轮廓外扩后羽化，固定位于轮廓之外的道具。整顶帽与耳朵沿用 P0 上方手绘轮廓。调焦起势时整块移动 `(1, 1)` 原生像素，呼吸时整块移动 `(0, 2)`，帽体的形状与尺寸保持一致。
- 标题、书堆（含 `AGING` / `REGENERATION`）、DNA 海报、挂画、黑目镜及相邻镜框、金属机身、桌面、蜡烛主体、架子和玻璃轮廓为 P0 硬保护区。烛火轨只在 `x 446–475, y 628–658` 的火焰及紧邻暖光里换画。实验台轨只在三个试管、绿培养皿与紫烧瓶的液体内换画，保留玻璃白色反光和液面边线。
- [loop.png](loop.png) 在 `534 × 485` 下逐帧解码，与 Pillow 输出逐像素一致。135 帧均为 `1/30 s`，总长 `4.500 s`，`loop=0`。开头和结尾为同一个叙事单程上的不同状态。第 0 帧逐像素等于相同取景的 P0，原生首帧也逐像素相同。原生及显示尺寸的硬保护区每帧对 P0 的 RGB 差分均为零。
- [preview.mp4](preview.mp4) 经 ffprobe 验证为 `534 × 485`、`30/1 fps`、135 帧、`4.500 s`。[原生首帧](keyframes/000-original.png) · [原生浅笑帧](keyframes/067-smile_calm.png) · [原生末帧](keyframes/134-end-smile.png) · [关键时刻总览](key-moments.jpg)。
- 生成脚本使用 Pillow 整帧配准和蒙版换画。禁用标识 `cv2`、`remap`、`OpticalFlow`、`addWeighted` 的源码扫描为零处。

## 入选的九张内置 ImageGen 原件

链接指向 ImageGen 输出的原始 PNG。提示词为实际调用时使用的英文原文。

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

### [smile_in](source/smile_in.png)

原件 `exec-d93cd2b6-0bf7-4a81-ba25-6cc932581ede.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: illustration-story. Edit the attached exact cropped full-body animation cel of an elderly hamster studying biology in watercolor and colored pencil. Trace the same edge-to-edge framing, exact geometry, thin black circular glasses, white forehead fibers, cream cheeks, pink ears, and the entire rigid green cap. Keep the head against the ocular with the far eye fully hidden. Lock the silhouette, colors, and angles of all microscope parts and neighboring props. Keep the tiny pink paw and torso connected and avoid major position changes. Preserve pencil grain and original tooth scale. The paw eases to its original relaxed holding pose. The visible left eyelid is still closed with a slightly thinner, softer ink crescent, above the exact original cheek, and right eyebrow above the ocular relaxes slightly. Let the very tiny mouth under the nose just begin curling upward, keeping the two tiny existing incisors in the same place. The effect is the split second when focus clicks, before a real smile.
```

### [smile_calm](source/smile_calm.png)

原件 `exec-b2138a61-8757-4c11-9764-9823871ec1f4.png`。以最初的浅笑候选为编辑目标，用 P0 角色裁切校正右眉。

```text
Use case: precise-object-edit. Image 1 is the exact attached animation cel to edit. Paint the identical 1315×1196 crop of the elderly hamster, keeping every position and silhouette unchanged. Keep the exact warm tiny raised omega mouth, tiny incisors, thin left peaked smiling eyelid fully closed inside the round lens, tiny pink nose, pink paw, anatomy, full rigid green hat, cozy watercolor and pencil texture, round cheeks, and the hidden far eye fully behind its original black microscope ocular. The ONLY change is the eyebrows: erase the short brown brow currently drawn above the large near lens on the left, preserving golden fur there. Add one short, thin, soft almost-horizontal brown eyebrow above the small FAR eyeglass rim on the right, at about x=865 and y=493 on this 1315×1196 image. This is the same original right-side brow from reference image 2, gently relaxed into a flatter soft arc and around the same length as the reference. Keep a little gap of brown fur between this tiny relaxed right brow and the black rim of the small right lens. Draw the rest exactly as image 1. Keep every background element edge to edge, no reframing or margins.
```

### [smile_breathe](source/smile_breathe.png)

原件 `exec-10ff60e1-1121-4d1f-9900-a2d7780b65e6.png`。以本轮入选的浅笑原件为编辑目标。

```text
Use case: precise-object-edit. Paint the next full edge-to-edge colored-pencil animation cel from this exact reference, matching crop and composition. Keep its tiny warm omega smile, tiny matching incisors, closed arched near eyelid, soft short RIGHT eyebrow above the far small eyeglass lens as shown, and keep the right eye entirely hidden behind the ocular. Retain the same exact geometry of the round eyeglasses, cap, nose, cheeks, and ears. For the breathing beat the face, cheeks and head including the entire rigid green cap settle down gently by just 4 to 5 pixels relative to this 1315-wide input (2 original native pixels). The closed-eye arch, brow, smile and tiny teeth all move together. The original right brow and small round lens must stay above the black ocular even during the dip. Keep the pink paw relaxed in the exact same place and keep all of the microscope and surroundings in their original positions. Please copy the original warm pencil hatching and retain all proportions and facial marks. Avoid any new lines or edits other than this slight organic dip.
```

### [candle_a](source/candle_a.png)

原件 `exec-22fc639e-2449-44a0-8adb-038eef2c9367.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: illustration-story. Edit this exact extreme close-up of a tiny hand-painted flame from a colored-pencil animation. Match the original edge-to-edge crop with the same fluffy orange and ivory hatching behind the candle and preserve its exact pale wick and dark wick cradle. Keep flame attached at exactly the same bottom point and keep it tiny with a similar soft golden-yellow palette and soft textured halo. Let the upper tip gently shift to the left and stretch by a very small amount. Slightly brighter warm pearl center, similar scale.
```

### [candle_b](source/candle_b.png)

原件 `exec-2c1f790b-f768-44d9-bf77-4340277394fa.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: illustration-story. Edit this exact extreme close-up of a tiny hand-painted flame from a colored-pencil animation. Match the original edge-to-edge crop with the same fluffy orange and ivory hatching behind the candle and preserve its exact pale wick and dark wick cradle. Keep flame attached at exactly the same bottom point and keep it tiny with a similar soft golden-yellow palette and soft textured halo. Let the upper tip gently shift to the right and become just a touch shorter and rounder. Keep the original wick alignment and close to the original brightness.
```

### [lab_1](source/lab_1.png)

原件 `exec-cacede83-8282-4965-bedd-7b6945cb56e5.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: precise-object-edit. Repaint exactly the attached narrow panoramic colored-pencil and watercolor laboratory crop, edge to edge and without any margins. Trace the focal length, proportions, and every existing outline. This is a single incremental animation frame. Copy the colored liquids EXACTLY: green, pink and blue test tubes on the left, emerald green culture dish and purple triangular flask on the right. KEEP all of the existing conspicuous irregular dark turquoise outlined bubble rings and light yellow and teal flecks, including the six or seven visible rings inside the purple liquid and the several recognizable large outlined rings across the green dish. Each ring needs to be clearly visible with similar contrast, color, outline thickness, and size to the input. Keep the multiple tiny dark rings in EACH of the green, pink and blue tubes. Keep the glass and white reflection strips and all rims identical. Do not simplify, attenuate, remove, or shrink the bubbles. Use the exact existing watercolor pigments. Move the group of large and small painted rings inside each liquid a very small increment upward, about one ring radius, and add one new tiny dark teal ring in the dish with subtly grainy hand-painted texture. Preserve the fills and their surfaces. Exactly the same wide framing.
```

### [lab_2](source/lab_2.png)

原件 `exec-8ccd5883-8974-43d7-bb92-d2bb2fe0bec4.png`。以对应的 P0 裁切为编辑目标。

```text
Use case: precise-object-edit. Repaint exactly the attached narrow panoramic colored-pencil and watercolor laboratory crop, edge to edge and without any margins. Trace the focal length, proportions, and every existing outline. This is a single incremental animation frame. Copy the colored liquids EXACTLY: green, pink and blue test tubes on the left, emerald green culture dish and purple triangular flask on the right. KEEP all of the existing conspicuous irregular dark turquoise outlined bubble rings and light yellow and teal flecks, including the six or seven visible rings inside the purple liquid and the several recognizable large outlined rings across the green dish. Each ring needs to be clearly visible with similar contrast, color, outline thickness, and size to the input. Keep the multiple tiny dark rings in EACH of the green, pink and blue tubes. Keep the glass and white reflection strips and all rims identical. Do not simplify, attenuate, remove, or shrink the bubbles. Use the exact existing watercolor pigments. Move the group of recognizable painted rings slightly upward from the input by about one bubble diameter. Keep rings apart and fully in the liquid, preserving the different ring sizes and contrast. Add one tiny grainy turquoise ring low in the purple liquid. Do not change the liquid surfaces. Exactly the same wide framing.
```
