# Phase 6.4 · Act 6 · Study biology.

本轮用内置 ImageGen 的 `precise-object-edit` 生成 11 张完整彩铅姿势，在 `P0` 上合成。原画来自 [老年分镜底板](../../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png) 的 `(965, 3, 1858, 842)` 裁切。初次惊喜表情与收尾表情分别取 [第五幕惊喜笑](../phase5.5/keyframes/054-aha-bulb-glow.png) 和 [第五幕满足笑](../phase5.5/keyframes/088-read_down.png) 作参考。配准复核后重绘了步距过大的起退、与锁定目镜冲突的惊喜和收尾，以及点头和转视线的过渡姿势。

## 动作与复核

| 帧 | 动作 |
| --- | --- |
| 000–043 | 保留原画起势，爪尖在调焦旋钮下方沿显微镜左臂抬落、回拨，回到原画停顿。 |
| 044–067 | 近侧眼从眯起到半睁、全睁，再切换到小张嘴惊喜笑。三步退离的帽扣向左位移约为 3、8、10 个显示像素，惊喜帧约为 11 个。小爪随惊喜略向上收。 |
| 068–086 | 由半月睁眼过渡到双弯月笑眼，轻点后重睁，视线开始向右下移动。 |
| 087–134 | 看向培养皿与紫色烧瓶附近，以右下方的小幅视线动作表现转向。中间再点一下，最后 16 帧停在 `admire`。 |

- 放大并排核对了 [053 惊喜](keyframes/053-discover.png)、[071 点头](keyframes/071-happy_nod.png)、[087 满足](keyframes/087-admire.png) 与两张第五幕基准。睁眼是深色圆豆形，眼内各一颗白色高光。三张都保留小粉鼻下的紧凑笑口和居中的小门牙，未见眼白、下眼睑褶皱或宽咧嘴。帽冠、帽檐和耳朵一起随头运动，保持原来的比例。远侧镜片及眼睛下缘有部分被原画目镜挡住。
- 在 Chrome 以 `534 × 485` 并排实播 Phase 6.3 与本轮 MP4。两段均解码 135 帧并播到 4.500 s。逐段查看播放采样后，本轮把原先的明显抽离跳转拆成可辨的近距离小步，结尾能读出点头、重新睁眼和向右下看。点头入势仍可见一次手绘换帧，退离后的表演保持逐姿势节奏。放大核查全部关键姿势的显微镜左臂，未见脱离小爪的粉色残片。
- Chrome 也实播了 APNG。在首圈抽查了原画、调焦、起退、惊喜、点头和收尾画面，并在约 4.8 s 抽到第二圈的 `focus_1`。各截图缩比核对后与对应 APNG 姿势一致。

## 合成与规格

[build.py](build.py) 用 Pillow 将完整供体图与标题、书堆、墙上挂画、DNA 海报、显微镜、试管架和烧瓶等静态锚点全图配准。以原画角色轮廓和位移包络作外扩蒙版，边缘羽化只落在外扩区域。角色和爪子由同一张绘制姿势提供。沿用 Phase 6.3 的显微镜左臂轮廓，把原画保护区盖回去，保护区以外按整张画稿直接换帧。脚本检查每张画在 `893 × 839` 原生尺寸与 `534 × 485` 输出尺寸下，标题、书堆、DNA 海报、挂画、显微镜机身、试管架、蜡烛、烧瓶、培养皿及蒙版范围外像素对 `P0` 的 RGB 差分均为零。

- [loop.png](loop.png) 的 135 帧已逐帧解码并和无损渲染逐像素比对。帧间隔为 `1/30 s`，总长 `4.500 s`，`loop=0`。第 0 帧逐像素等于相同取景的 `P0`。[原生首帧](keyframes/000-original.png) · [原生末帧](keyframes/134-end-admire.png)
- [preview.mp4](preview.mp4) 经 ffprobe 确认 `534 × 485`、`30/1 fps`、135 帧、`4.500 s`。[关键时刻总览](key-moments.jpg)
- 生成脚本仅做整图静态配准与蒙版换帧。扫描确认脚本中没有 `cv2`、`remap`、`OpticalFlow` 或 `addWeighted`。

## 入选的 11 张 ImageGen 原件与提示词

每个链接都是未改动的完整原件。各段保留工具调用时使用的完整英文提示词。

### [focus_1](source/focus_1.png)

编辑目标为锁定底板 `P0`。ImageGen 原件编号 `exec-46352cba-6d4d-4d11-bb62-dc0c0b3cde9a.png`。

```text
Use case: precise-object-edit. Output a single full-frame colored-pencil storybook animation cel. Image 1 is the sole scene to edit. Match its exact scene scale, framing, crop, lighting and strokes. Preserve every background and foreground item, typography, and the EXACT microscope silhouette, location and lighting. Keep the full elderly hamster coherent and on model, including gray-white forehead hatching, warm brown body, full cream cheeks, pink ears, tiny pink nose, fine black circular eyeglasses and the original round cream-and-green cap. Keep cap and head together, retaining the cap size and silhouette. Keep torso fixed. Small comic timing step, trace the existing outlines as closely as possible outside the few moved landmarks. All distances are on the original 893 x 839 canvas. Do not scale up the eyes or lenses. Dark ink bead eyes with one tiny glint each, absolutely no human eyeball whites, eyelid folds, lower lids or rings within the eye. Draw the mouth right beneath the pink nose as a tiny centered rounded hamster omega, plus tiny centered incisors, never a wide grin. Pose FOCUS 1. Keep the squint and mouth exactly as original. Cap crown original near (454,231), nose original near (545,462). Move the entire head together just 2 pixels diagonally toward the eyepiece (right and down). Tip of one pink digit lifts a few pixels at the existing paw around (532,580), getting ready to turn the focus dial without crossing the left silver edge of the microscope. Extremely subtle.
```

### [focus_2](source/focus_2.png)

编辑目标为锁定底板 `P0`。ImageGen 原件编号 `exec-3fa54df2-0220-40ee-90c6-d4f1e764e689.png`。

```text
Use case: precise-object-edit. Output a single full-frame colored-pencil storybook animation cel. Image 1 is the sole scene to edit. Match its exact scene scale, framing, crop, lighting and strokes. Preserve every background and foreground item, typography, and the EXACT microscope silhouette, location and lighting. Keep the full elderly hamster coherent and on model, including gray-white forehead hatching, warm brown body, full cream cheeks, pink ears, tiny pink nose, fine black circular eyeglasses and the original round cream-and-green cap. Keep cap and head together, retaining the cap size and silhouette. Keep torso fixed. Small comic timing step, trace the existing outlines as closely as possible outside the few moved landmarks. All distances are on the original 893 x 839 canvas. Do not scale up the eyes or lenses. Dark ink bead eyes with one tiny glint each, absolutely no human eyeball whites, eyelid folds, lower lids or rings within the eye. Draw the mouth right beneath the pink nose as a tiny centered rounded hamster omega, plus tiny centered incisors, never a wide grin. Pose FOCUS 2. Keep the left squint, hidden right eye and mouth as original. Move the head and cap together 3 pixels down-right, nose near (548,465). The tiny paw is still at (534,583); the upper pink finger flexes down a few pixels against the left edge of the microscope, as if nudging the focus dial down a notch. Keep all the ink and silver edge of the microscope intact and visible.
```

### [focus_3](source/focus_3.png)

编辑目标为锁定底板 `P0`。ImageGen 原件编号 `exec-094d4762-331c-487e-89d7-f87dbeecfcc6.png`。

```text
Use case: precise-object-edit. Output a single full-frame colored-pencil storybook animation cel. Image 1 is the sole scene to edit. Match its exact scene scale, framing, crop, lighting and strokes. Preserve every background and foreground item, typography, and the EXACT microscope silhouette, location and lighting. Keep the full elderly hamster coherent and on model, including gray-white forehead hatching, warm brown body, full cream cheeks, pink ears, tiny pink nose, fine black circular eyeglasses and the original round cream-and-green cap. Keep cap and head together, retaining the cap size and silhouette. Keep torso fixed. Small comic timing step, trace the existing outlines as closely as possible outside the few moved landmarks. All distances are on the original 893 x 839 canvas. Do not scale up the eyes or lenses. Dark ink bead eyes with one tiny glint each, absolutely no human eyeball whites, eyelid folds, lower lids or rings within the eye. Draw the mouth right beneath the pink nose as a tiny centered rounded hamster omega, plus tiny centered incisors, never a wide grin. Pose FOCUS 3. The head stays with its right lens at the eyepiece, nose around (547,464), top cap button around (456,233). Keep the left eye squint. Change its right short eyebrow just a couple of pixels as it comes into focus. Upper pink fingertip eases upward by 3 pixels around (534,580) in a small counter-turn. Preserve the exact small paw and cheek silhouettes otherwise.
```

### [back_1](source/back_1.png)

编辑目标为锁定底板 `P0`。ImageGen 原件编号 `exec-095ea300-e7bf-45da-af29-3cd7c0bf14a7.png`。

```text
Use case: precise-object-edit. Create one complete full-scene storyboard cel directly from the target image. Trace the camera, props, title and exact microscope position. First almost imperceptible backward flinch while still at the microscope, only a 3 pixel move up-left in the whole head and hat relative to the original 893-pixel canvas. Pink nose must stay almost exactly where it is, cap button stays immediately above the same spot. Keep all head outlines within a few pixels of the originals. Preserve the original narrow left black eyelid dash, with its center barely swelling upward by a single pixel. Left eye is still a slim convex ink dash and cannot yet show a visible round black bead or white reflection. Keep the right eye fully hidden by the eyepiece, original tiny two centered incisors below the nose and pink paw beside the microscope. Render the full continuous elderly hamster in the original detailed colored pencil strokes. Keep the same shape of the cream and dark green cap, cream cheeks and ears. The change should be so slight that the two images could show consecutive frames.
```

### [back_2](source/back_2.png)

编辑目标为锁定底板 `P0`。ImageGen 原件编号 `exec-08056b3c-cc00-432c-a495-5d9ed253574c.png`。

```text
Use case: precise-object-edit. Output a single full-frame colored-pencil storybook animation cel. Image 1 is the sole scene to edit. Match its exact scene scale, framing, crop, lighting and strokes. Preserve every background and foreground item, typography, and the EXACT microscope silhouette, location and lighting. Keep the full elderly hamster coherent and on model, including gray-white forehead hatching, warm brown body, full cream cheeks, pink ears, tiny pink nose, fine black circular eyeglasses and the original round cream-and-green cap. Keep cap and head together, retaining the cap size and silhouette. Keep torso fixed. Small comic timing step, trace the existing outlines as closely as possible outside the few moved landmarks. All distances are on the original 893 x 839 canvas. Do not scale up the eyes or lenses. Dark ink bead eyes with one tiny glint each, absolutely no human eyeball whites, eyelid folds, lower lids or rings within the eye. Draw the mouth right beneath the pink nose as a tiny centered rounded hamster omega, plus tiny centered incisors, never a wide grin. Pose BACK 2. A very small 8-pixel head step away from the eyepiece. Cap button (448,225), nose (539,455), left lens center (469,443), right lens center (585,431). Left eye opens halfway as a black rounded bead beginning to appear, right glint just above eyepiece and right eye still partly hidden. Tiny mouth just parting with soft curiosity. Keep lower cheeks and pink paw at original scale and position.
```

### [back_3](source/back_3.png)

编辑目标为最终 `discover` 整图。ImageGen 原件编号 `exec-c44e34d2-e8cf-4c31-86c6-0ee35e534fab.png`。

```text
Use case: precise-object-edit. Return a single full-frame cel with the exact scale, silhouette, framing, tiny colored pencil marks, warm lighting and fixed lab props of image 1. This is the split-second before the existing excited smile. Trace the cream-and-green cap and head shape nearly exactly, and keep all lab equipment fixed, especially the eyepiece. Preserve the two dark round shiny pin-glint bead eyes and fine round lenses in their exact visible positions; both must be clearly visible above the eyepiece. Let the head settle just 1–2 pixels toward the scope. Make the mouth a much smaller round opening with just a tiny dark gap beneath the centered upper teeth, a pre-smile. Make the soft short eyebrows slightly less raised. The small pink paw is a few pixels lower at the left edge of the microscope. Full figure with no displacement larger than 3 pixels.
```

### [discover](source/discover.png)

编辑目标为`back_3` 第一张复绘候选 `exec-4d26874e-d033-49af-94e9-feb036e8830b.png`。ImageGen 原件编号 `exec-65be67ef-e403-401a-b88f-7e30efe27343.png`。

```text
Use case: precise-object-edit. Render one full-scene animation cel with the exact scale, composition and colored-pencil marks in image 1. The entire hamster stays coherent; copy the hat and body outlines to within just 4 pixels of the input, keeping the glasses shape and size and exact scope and lab props. The pink nose remains where it is, nudging only a few pixels gently up-left. Make the small open omega smile more delighted: a tiny upturn under the nose and two centered upper incisors, small dark opening warm at its bottom, no wide grin. Keep the near eye round and jet black with one pinpoint catchlight. Raise the far black bead and far lens a little so the full dark bead with ONE pinpoint catchlight can be seen in golden fur ABOVE the top edge of the existing eyepiece, with just a little golden space between the dark eye and the dark scope. Use the same circular black bead style as the near eye, no white sclera or eyelid folds anywhere. Add very short curved happy brows. Curl the small pink paw just slightly up off the arm beside the knob. Freeze background and instrument. The effect is a small expression change from the input, keeping its alignment.
```

### [happy_nod_in](source/happy_nod_in.png)

编辑目标为最终 `happy_nod` 整图。ImageGen 原件编号 `exec-287a06c5-0190-4fe7-ab9a-9ebcafa5c111.png`。

```text
Use case: precise-object-edit. Paint one complete next cel with exactly the same 3/4 elderly hamster head size, cap silhouette, scene scale, title, lab equipment, fine round black glasses, gray forehead, pink ears and nose, fluffy cheeks, pencil hatching and background layout as the attached image. Lock cap button, outer edges of head and black microscope eyepiece to the existing pixels. Tiny expression change, with no head translation larger than 2 pixels. Keep both eyes visible within the existing round lenses. Never introduce white sclera or any lower eyelid creases. Full frame, no crops. Draw the instant just before both eyes reach the existing smiling curves. Turn the two arcs into tiny half-open, convex black crescent beads with the plump cheeks rising underneath. Each eye has one tiny glint, the rest is black. Keep the same compact omega smile and small centered front teeth. Keep the chin and pink paw as in the input.
```

### [happy_nod](source/happy_nod.png)

编辑目标为`back_3` 首轮候选 `exec-8f137611-0e61-4017-830c-d7ee0c1e29d6.png`。ImageGen 原件编号 `exec-95060271-4d5f-4654-b07f-524610b81869.png`。

```text
Use case: precise-object-edit. Draw one complete next animation cel of exactly image 1 at the same full scene scale/crop. Preserve all text, props, microscope location and outlines. Copy precisely the size and shape of the attached grey-furred elderly hamster, including its fine circular black glasses, pink nose, ear and cream-and-green hat silhouette. Keep the head planted in the exact existing place with at most a couple pixels of movement. Keep both eyes clearly visible above or to the left of the exact eyepiece outline. Keep existing small pink paw in the same vicinity and retain full original body. No white sclera, lower eyelids or anthropomorphic creases in any eye. Individual pencil marks and texture should match. A gentle warm happy nod after the discovery. Both eyes close into two small upturned ink arches shaped ∩, drawn well within the existing two circular lenses. Right closed eye is entirely above the black eyepiece. Bring the chin and nose down only 3 pixels. Draw a compact sweet omega under the pink nose and two tiny CENTRAL top front teeth naturally centered between its curves. Both cheeks rise very slightly. Keep the cap button in its existing position and copy the rest of the character.
```

### [admire_in](source/admire_in.png)

编辑目标为最终 `admire` 整图。ImageGen 原件编号 `exec-e5e70fac-de68-48bd-96f8-887c4c61ff85.png`。

```text
Use case: precise-object-edit. Paint one complete next cel with exactly the same 3/4 elderly hamster head size, cap silhouette, scene scale, title, lab equipment, fine round black glasses, gray forehead, pink ears and nose, fluffy cheeks, pencil hatching and background layout as the attached image. Lock cap button, outer edges of head and black microscope eyepiece to the existing pixels. Tiny expression change, with no head translation larger than 2 pixels. Keep both eyes visible within the existing round lenses. Never introduce white sclera or any lower eyelid creases. Full frame, no crops. Draw the instant before the existing satisfied rightward gaze. Keep the tiny omega smile and tiny two teeth. Eyes are two perfectly black circular beads with one pin glint each, in the same lenses. Move the beads just 2 pixels up-left within the lenses, which must remain close to their original placements. The body, paw, cap and scene should match almost exactly, allowing a tiny anticipatory chin lift.
```

### [admire](source/admire.png)

编辑目标为`back_3` 首轮候选 `exec-8f137611-0e61-4017-830c-d7ee0c1e29d6.png`。ImageGen 原件编号 `exec-77a9c2bf-a874-421c-9a61-00a318b86520.png`。

```text
Use case: precise-object-edit. Draw one complete next animation cel of exactly image 1 at the same full scene scale/crop. Preserve all text, props, microscope location and outlines. Copy precisely the size and shape of the attached grey-furred elderly hamster, including its fine circular black glasses, pink nose, ear and cream-and-green hat silhouette. Keep the head planted in the exact existing place with at most a couple pixels of movement. Keep both eyes clearly visible above or to the left of the exact eyepiece outline. Keep existing small pink paw in the same vicinity and retain full original body. No white sclera, lower eyelids or anthropomorphic creases in any eye. Individual pencil marks and texture should match. The joyful last pose, noticing the green petri dish and purple flask at the bottom-right. Keep the existing lens positions and cap anchored as in image 1. The two existing black bead eyes glance a tiny amount down and to the right, no white sclera, single pinpoint highlight on each. The far black eye MUST remain visible, with a sliver of surrounding golden fur between pupil and black eyepiece; keep it in the upper-left space next to the eyepiece as rendered in the input (subtle gaze is more important than geometric movement). Redraw the mouth as the tiniest centered satisfied omega smile with a short tip of tooth, on the upper lip immediately under the pink nose, warm contentment. No lower incisors, huge lip opening, or wide grin. Relax the tiny paw a couple pixels against their chest.
```
