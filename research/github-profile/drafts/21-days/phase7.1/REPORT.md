# Phase 7.1 · Act 7「Reverse aging.」

## 原画与取景

从九格原图 `hamster-storyboard-v1.png`（1254 × 1254）裁取 `[20, 827, 386, 372]` 作为 P0，沿用 `story.js` 的 4.600 秒。原画中仓鼠已经闭着笑眼仰饮，胸腹可见三处深灰毛簇，左右还有飘散的灰毛。左上为标题，左下是四本书，右下是桌上玻璃器皿，最下缘为摊开的笔记本和桌面。

输出 534 × 485，按 `xMidYMin slice` 放大，顶部对齐，底部裁去约 21.42 个原生像素。瓶口、双爪、耳帽、胸腹毛色和动效星芒都位于可视区。桌面和笔记本完整保留在原生关键帧中，输出只显示原取景框内的部分。

## 动作节奏

| 帧（含首尾） | 开始时间 | 姿势与画面 |
|---|---:|---|
| 000–013 | 0.000 s | P0，原画喝药定格 |
| 014–017 | 0.467 s | `Y_gulp_in`，瓶底微抬 |
| 018–039 | 0.600 s | `Y_gulp`，仰饮，腮帮鼓起，瓶内蓝液减少 |
| 040–043 | 1.333 s | `Y_gulp_in`，从吞咽过渡到放瓶 |
| 044–046 | 1.467 s | `Y_lower_in`，瓶口离开嘴边，深灰毛簇变淡 |
| 047–049 | 1.567 s | `Y_lower_out`，同一只爪把瓶继续降向胸前，仅余浅灰毛痕 |
| 050–073 | 1.667 s | `Y_young`，胸腹灰毛褪净，明亮睁眼，暖金星点显露 |
| 074–080 | 2.467 s | `Y_young_joy`，轻抬鼻尖，双眼弯成笑眼 |
| 081–101 | 2.700 s | `Y_young`，停留让观众看清变化 |
| 102–104 | 3.400 s | `Y_lower_out`，复位起势 |
| 105–107 | 3.500 s | `Y_lower_in`，抬瓶 |
| 108–112 | 3.600 s | `Y_gulp_in`，瓶口回到嘴边 |
| 113–137 | 3.767 s | P0，稳定归位至 4.600 s |

## ImageGen 原件

使用内置 ImageGen，任务类型 `precise-object-edit`。初始编辑输入为整幅 P0，经 Lanczos 放大 4 倍至 1544 × 1488。`Y_lower_out` 以 `Y_lower_in` 和 `Y_young` 为连续性参考。`Y_young_joy` 以 `Y_young` 为编辑源，并参考 4 倍 P0 的笑眼。下列文件为采用的工具输出原件副本。

| 副本 | ImageGen 原文件 |
|---|---|
| `source/Y_gulp_in.png` | `exec-56ce5963-9181-4ee3-8704-1b79c144da9a.png` |
| `source/Y_gulp.png` | `exec-4f23be1b-3012-4b1c-b471-d7f7df90c6e6.png` |
| `source/Y_lower_in.png` | `exec-f9d4849b-3149-400d-97ed-b27c7335105d.png` |
| `source/Y_lower_out.png` | `exec-eb6614cb-d87d-4744-b3d5-a155131e829d.png` |
| `source/Y_young.png` | `exec-9b30ba99-63d8-46cf-85f4-b7db5cba36a4.png` |
| `source/Y_young_joy.png` | `exec-10adbf1c-864f-4772-8774-39cec35b16de.png` |

<details>
<summary>六条最终提示词</summary>

### Y_gulp_in

```text
Use case: precise-object-edit. Edit this exact full Act 7 storyboard panel, single image, matched aspect and bounds, camera fixed, no new border. Change only the local pose described below. Keep exact coordinates and design of title typography, left stack of books, bottom foreground and notebook, right hand side desk glass, shelves and wall. The same plump orange and cream hamster must be immediately identifiable: maintain original scale, cheeks, tiny pink nose, both broad round pink ears, green white trucker cap with dark green bill and light diagonal color-pencil hatching, and original brown contour. Keep imperfect layered colored-pencil fur grain and warm paper watercolor, no digital polish or neon. The flask is the very same one as the source: broad elliptical flat base, clear sloping glass shoulders, dark blue pencil double contour, little narrow neck and rim, pale blue liquid, held by the same viewer-left paw through the whole pose. Act locally on the source pose and keep all other shapes as close as possible. No additions outside the painted character and immediately nearby existing magic marks. Maintain the distant wall/shelf texture.
Draw a small anticipation pose, bring flask's wide base a little higher (roughly 5 source pixels), little neck still sealed to the mouth, blue level just slightly lower. Tip cap and face back by only a few degrees with cheeks beginning to puff, original cheerful closed crescent eyes, keep the other paw and all dark gray chest tufts unchanged. Keep the magic and background exactly where they are.
```

### Y_gulp

```text
Use case: precise-object-edit. Edit this exact full Act 7 storyboard panel, single image, matched aspect and bounds, camera fixed, no new border. Change only the local pose described below. Keep exact coordinates and design of title typography, left stack of books, bottom foreground and notebook, right hand side desk glass, shelves and wall. The same plump orange and cream hamster must be immediately identifiable: maintain original scale, cheeks, tiny pink nose, both broad round pink ears, green white trucker cap with dark green bill and light diagonal color-pencil hatching, and original brown contour. Keep imperfect layered colored-pencil fur grain and warm paper watercolor, no digital polish or neon. The flask is the very same one as the source: broad elliptical flat base, clear sloping glass shoulders, dark blue pencil double contour, little narrow neck and rim, pale blue liquid, held by the same viewer-left paw through the whole pose. Act locally on the source pose and keep all other shapes as close as possible. No additions outside the painted character and immediately nearby existing magic marks. Maintain the distant wall/shelf texture.
Draw a gentle but legible gulp, tip the flask wide base up roughly 12 source pixels, keep little neck sealed to the mouth and the bottle exactly same size. Show a little less blue liquid. Character tilts head and original cap back slightly only; cheeks puff in happy swallowing, both eyes still original happy closed crescents. Keep dangling right paw, all gray chest tufts and background.
```

### Y_lower_in

```text
Use case: precise-object-edit. Edit this exact full Act 7 storyboard panel, single image, matched aspect and bounds, camera fixed, no new border. Change only the local pose described below. Keep exact coordinates and design of title typography, left stack of books, bottom foreground and notebook, right hand side desk glass, shelves and wall. The same plump orange and cream hamster must be immediately identifiable: maintain original scale, cheeks, tiny pink nose, both broad round pink ears, green white trucker cap with dark green bill and light diagonal color-pencil hatching, and original brown contour. Keep imperfect layered colored-pencil fur grain and warm paper watercolor, no digital polish or neon. The flask is the very same one as the source: broad elliptical flat base, clear sloping glass shoulders, dark blue pencil double contour, little narrow neck and rim, pale blue liquid, held by the same viewer-left paw through the whole pose. Act locally on the source pose and keep all other shapes as close as possible. No additions outside the painted character and immediately nearby existing magic marks. Maintain the distant wall/shelf texture.
Draw the intermediate pose leaving the mouth, flask's neck and rim slightly separated from the muzzle and lowered about 16 source pixels; rotate only slightly toward upright by drawing the whole flask and wrist naturally, same viewer-left paw. About a third of the blue dose remains. Tiny pink nose and both cheerful crescent eyes. Head comes a little more upright. All gray marks on chest and stomach become smaller, fainter, and fluffier. Existing surrounding gray tufts drift and soften, a few small soft pale golden colored-pencil stars brighten just beside the character.
```

### Y_lower_out

```text
Use case: precise-object-edit. Edit only input 1, which is the exact full in-progress lowering pose. Input 2 is the young pose immediately after it, solely a guide to where the same bottle and round face are heading. Return one image in input 1's crop, identical camera. Preserve all book/title/notebook/glassware/wall/shelf positions, warm yellow watercolor paper and colored-pencil hatching. Draw the coherent halfway pose between the two references. Bottle in the same left paw halfway down: at native 386 × 372 scale its rim is centered near x135 y165, its flat elliptic base near x127 y209, with only a small amount of pale blue liquid. Keep the exact same glass shape, dark blue pencil outline and size, barely leaning. Do not add any extra paw or bottle. The hamster head, fur contours and original green white trucker cap with original orange pink ears also shift halfway between references by just a few pixels. Two happy closed crescents, the same small delighted smile; face slightly more front-facing than input 1 but not wider or higher than input 2. The fainter three chest tufts just before disappearing, leave only one soft trace of gray there and a few scattered little gray pencil fibers. Nearby existing small hand-painted warm gold glints. No neon, white sclera, extra lighting, or smooth marker rendering. Every object in the hand and every point of contact is hand-painted coherently.
```

### Y_young

```text
Use case: precise-object-edit. Edit this exact full Act 7 storyboard panel, single image, matched aspect and bounds, camera fixed, no new border. Change only the local pose described below. Keep exact coordinates and design of title typography, left stack of books, bottom foreground and notebook, right hand side desk glass, shelves and wall. The same plump orange and cream hamster must be immediately identifiable: maintain original scale, cheeks, tiny pink nose, both broad round pink ears, green white trucker cap with dark green bill and light diagonal color-pencil hatching, and original brown contour. Keep imperfect layered colored-pencil fur grain and warm paper watercolor, no digital polish or neon. The flask is the very same one as the source: broad elliptical flat base, clear sloping glass shoulders, dark blue pencil double contour, little narrow neck and rim, pale blue liquid, held by the same viewer-left paw through the whole pose. Act locally on the source pose and keep all other shapes as close as possible. No additions outside the painted character and immediately nearby existing magic marks. Maintain the distant wall/shelf texture.
Draw the gentle reveal. Character is a little more upright with the original green and white cap, torso at the same size and position. Both eyes now wide awake and bright, modest dark brown near-round eyes with small white catchlights, no white sclera, small delighted open smile with tiny pink nose. Same round cheeks, ears and markings. Viewer-left paw naturally grips the same original triangular flask lowered in front of the left side of chest, within the hamster silhouette, broad base nearly upright, with a little blue liquid at the bottom. Keep viewer-right paw. Erase all gray fur patches on chest and belly, replacing with contiguous original cream and orange colored-pencil fur texture. Gray floating tufts become tiny faint pencil flecks; small warm gold pencil stars, no added glare or digital bloom. Keep exact hamster dimensions and body placement.
```

### Y_young_joy

```text
Use case: precise-object-edit. Edit this exact full Act 7 storyboard panel, single image, matched aspect and bounds, camera fixed, no new border. Change only the local pose described below. Keep exact coordinates and design of title typography, left stack of books, bottom foreground and notebook, right hand side desk glass, shelves and wall. The same plump orange and cream hamster must be immediately identifiable: maintain original scale, cheeks, tiny pink nose, both broad round pink ears, green white trucker cap with dark green bill and light diagonal color-pencil hatching, and original brown contour. Keep imperfect layered colored-pencil fur grain and warm paper watercolor, no digital polish or neon. The flask is the very same one as the source: broad elliptical flat base, clear sloping glass shoulders, dark blue pencil double contour, little narrow neck and rim, pale blue liquid, held by the same viewer-left paw through the whole pose. Act locally on the source pose and keep all other shapes as close as possible. No additions outside the painted character and immediately nearby existing magic marks. Maintain the distant wall/shelf texture.
Input 1 is the exact young pose to edit, input 2 is the original panel P0 for the crescent expression and texture. Return only the edited version of input 1. Keep all of input 1's positions including same flask, left paw, body and clean cream-orange chest with zero gray patches. Keep its broad rounded head, right paw, both pink ears and the original green-and-white cap. Paint a tiny delighted upward nod of just a couple native pixels: both eyes completely closed into clear upward arches ^^ as in the P0, no straight eyelid lines, while the pink nose and pleased open smile rise an almost imperceptible amount. Keep the muzzle width and silhouette. Retain the exact golden pencil star positions and soft warm light of input 1. The eyes and chin are the center of change, trace the periphery and keep the lowered flask in the exact same place and shape as input 1.
```

</details>

## 配准与遮罩

沿用 Phase 4.2 和 Phase 6.1 的整图像素配准方法。以标题、架上植物、两条书脊、右侧瓶盖和笔记本为静态边缘锚点，搜索 ±3% 缩放和 ±8 原生像素平移，按截断边缘误差选取配准。六张原件的最优参数均为 `(0%, 0, 0)`，以 Lanczos 还原到 386 × 372。

移动范围包含仓鼠、持瓶爪和紧邻它的灰毛与金色光点。书堆、桌面与笔记本、右下玻璃器皿为硬保护区。两张仰饮姿势局部收紧遮罩，保留原画的胸腹和灰毛。睁眼与笑眼用同一张年轻身体底板，笑眼只替换鼻口、双眼和邻接面部线条，持瓶和胸腹逐像素保持。空间羽化限于遮罩内部。所有时间变化使用完整姿势直接换帧。缩放到成品后重新写回对应的静态像素，消除 Lanczos 采样带来的边界改变。

## 自检结果

- 逐张对照 P0。两张仰饮图都能读到闭合弯月和蓝液减少，瓶嘴与口部相接。放瓶两张原件保留同一只爪、三角轮廓与蓝色玻璃描线，瓶底转到胸前时可以看见较少的蓝液。年轻姿势胸腹三处灰毛净退，睁眼时为深褐圆眼与小白高光，笑眼为两条完整弯月。毛发仍有彩铅排线，星芒与灰毛沿用暖色水彩纸底。年轻原件的耳位稍有变化，已修正合成边界以保全整只耳朵。放瓶至睁眼时可见手绘轮廓和排线的轻微换帧。
- 原生和显示尺寸的非遮罩区、硬保护区 RGB 差异均为 0 像素。第 0 帧与第 137 帧逐像素匹配对应尺寸的 P0。APNG 的 138 帧解码后逐帧匹配渲染，帧延时均为 `1/30 s`，`loop=0`。FFprobe 核对 MP4 为 534 × 485、30 fps、138 帧、4.600 秒。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 连续实播 10.637 秒。106 张截图均与 APNG 中某一姿势逐像素一致。两轮都按顺序捕获了两段放瓶、褪灰、睁眼、笑眼及复位，截图中的书脊、桌面器皿和标题位置稳定。逐张查看两轮浏览器取样，蓝瓶始终由同一只爪握住，放瓶与褪灰同时发生，胸腹返年轻的变化清晰可读。

## 复现

在本目录运行 `python3 build.py`。需要 Pillow 和带 APNG、libx264 编码器的 FFmpeg。脚本从仓库原画和 `source/` 生成八张原生关键帧、无损 APNG、MP4 和每格 534 × 485 的对照图。
