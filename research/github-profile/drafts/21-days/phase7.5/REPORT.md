# Phase 7.5 · 第七幕「灰毛渐褪」

沿用 Phase 7.2 的橙白仓鼠。开场保留三簇深灰色腹毛，喝药与放瓶期间，墙前没有离体灰毛。药瓶放稳后，三簇灰毛从两侧贴身离体，飘向外侧，变成细银丝和金色微光，随后消失。腹毛同步淡去，单轮在睁眼的年轻姿势结束。

[MP4 预览](preview.mp4) · [无损 APNG](loop.png) · [12 格关键画面](key-moments.jpg) · [构建脚本](build.py)

## 画板与合成

逐字节复用 Phase 7.2 的九张指定源画板和 Phase 7.4 的 `Y_shed_3.png`。仅用内置 ImageGen 的 `precise-object-edit` 生成 [Y_shed_1](source/Y_shed_1.png) 和 [Y_shed_2](source/Y_shed_2.png)。每次提交两张 1544 × 1488 参考图。返回的两张画板均为 1278 × 1231，使用 P0 的标题、货架、书脊、瓶盖和笔记本注册到 386 × 372，额外缩放与平移均为零。

用 Phase 7.2 的年轻墙面清除三个原有浮毛区，并对两个淡化关键帧执行相同清理后再放大供 ImageGen 使用。开场保留 P0 原腹毛，f044、f052、f064 的腹区像素分别与 Phase 7.2 的 f044、f055、f066 一致。三张掉毛画板仅供两侧墙面的三个羽化窗口使用。第一张画板出图偏外，构建时提取银灰笔触并移至贴身位置。第二张只移动局部画板相对清洁墙面的像素差，微调三束细丝的位置。以每簇指定坐标为准，左束和右上束的横向位移略超过通用的 18–25 原生像素范围。

<details>
<summary>两张内置 ImageGen 画板的完整提示</summary>

**Y_shed_1** · 主图为清理后的 Phase 7.2 f055，参考图为 P0。

> Use case: precise-object-edit. Edit image 1 only, the exact golden colored-pencil scene of the orange-and-cream hamster. Image 2 is the original P0 and serves solely as a style reference for its three curved silver-grey fur tufts. Preserve image 1 composition, all pixels outside the 3 tiny areas, hamster, orange fur, closed happy eyes, green cap, pink ears, smile, lowered blue flask, half-faded grey belly tufts, background and lights, title, books and glassware. Paint exactly three small, crisp compact curved dark silver-grey clumps of pencil fur, just lifting off near the flanks with a narrow clear golden gap from the hamster. Placements are in native 386×372 coordinates (the provided image is 4×): viewer left tuft center (66,175), curving C-shaped and staying left of the orange edge, moving a few pixels left if necessary; upper right center (322,196), curving and slightly larger, to the right of the orange edge; lower right wispy smaller center (312,236), staying on the golden wall between the paw and glassware. No touches on hamster/props; do not paint movement arcs or any additional tufts. Approximate center pixels in the 1544×1488 reference are (264,700), (1288,784), (1248,944). Leave a warm golden wall round each compact tuft. Match image 2 colored-pencil strand detail and grey tones. Preserve framing and aspect ratio exactly.

**Y_shed_2** · 主图为清理后的 Phase 7.2 f066，参考图为已注册的 `Y_shed_1`。

> Use case: precise-object-edit. Input 1 is the one and only edit target, the clean exact golden colored-pencil scene with the smiling orange-and-cream hamster, lowered blue flask and its extremely faint (~18%) belly grey strands. Input 2 is only a reference for the recognizable curved shape and stroke direction of the three floating tufts. Preserve input 1 exactly except for three small wall edits. Draw the next animation pose of the same three clumps as thinner, translucent silvery-grey colored-pencil strands, with about half the density and contrast, fraying outward into a few minuscule golden glints. The final fixed placements on the 1544×1488 image are left C curl at (152,680), upper right curved tuft at (1416,768), lower right tiny wisp at (1336,928). Equivalently they are at (38,170), (354,192), (334,232) in the native 386×372 view. The intended animation motion is outward from the hamster to these absolute points. Left curl floats in golden wall well above the book pile, upper right in golden wall toward the outer edge, lower right in clear space above and to the left of the tall bottle cap. Make each shape small, airy, feather-weight and visibly grey enough to read on the warm wall. Keep the whole orange body, pose, cap, ears, closed eyes, smile, lowered blue flask, pink paws, faint belly wisps, title, furniture and golden backdrop exactly as they are in input 1. No motion arcs, rectangles, shadows, text changes or extra tufts. Preserve composition and aspect ratio exactly.

</details>

## 帧序

| 帧范围 | 姿势 |
| --- | --- |
| 000–009 | `original_clean` |
| 010–013 | `Y_gulp_in` |
| 014–029 | `Y_gulp` |
| 030–033 | `Y_gulp_in` |
| 034–038 | `Y_lower_in_grey` |
| 039–043 | `Y_lower_out_grey` |
| 044–051 | `Y_fade_1_clean` |
| 052–063 | `Y_shed_1` |
| 064–075 | `Y_shed_2` |
| 076–085 | `Y_shed_3` |
| 086–091 | `Y_young_joy` |
| 092–115 | `Y_young` |
| 116–124 | `Y_young_joy` |
| 125–137 | `Y_young` |

## 验证

- 已查看 12 格关键画面和 f000、f052、f064、f076 单帧。全程为橙白仓鼠。f000–051 无离体灰毛，f052 三簇贴身离体，f064 三簇移远并变细，f076 仅剩极淡的断丝与金点，f086 起完全消失。墙面未见矩形接缝，书堆、玻璃器皿与毛束之间留有间隔。
- 原生帧与导出帧在静态道具区域均与 P0 逐像素相同。f044–091 在腹区和三处浮毛窗口之外，与 `Y_young_joy` 逐像素相同，涵盖帽子、耳朵、五官、药瓶和双爪。
- `FADE_BELLY` 相对年轻闭眼帧的平均 RGB 绝对差严格递减至零，单位为 8 位通道值。淡化比例描述笔触观感，这些数值衡量整个腹区的像素差。

| f044 | f052 | f064 | f076 | f086 |
| ---: | ---: | ---: | ---: | ---: |
| 28.945 | 13.117 | 8.373 | 0.000 | 0.000 |

- 原生关键帧为 386 × 372，按 `xMidYMin slice` 导出 534 × 485。APNG 的 138 帧逐像素匹配渲染输入，每帧 1/30 秒，`loop=0`。FFprobe 确认 MP4 为 138 帧、30 fps、4.600 秒，H.264 `yuv444p`。导出使用 `libx264 -crf 16 -pix_fmt yuv444p -movflags +faststart`。
- Google Chrome 158.0.8127.36 以 534 × 485、DPR 1 播放。210 张 APNG 截图均与对应导出图像逐像素相同，捕获三轮完整的姿势顺序。MP4 正常播放至 4.600 秒并结束。

| 文件 | 字节 |
| --- | ---: |
| `loop.png` | 3,276,772 |
| `preview.mp4` | 403,092 |
| `key-moments.jpg` | 2,331,751 |
| `keyframes/`（12 张） | 3,648,884 |
| `source/`（12 张） | 31,250,744 |
