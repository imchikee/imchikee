# Phase 7.7 · 第七幕「灰霜渐褪」

[MP4 预览](preview.mp4) · [无损 APNG](loop.png) · [12 格动作对照](key-moments.jpg) · [构建脚本](build.py)

Phase 7.6 的 8 张画板逐字节复用。重新绘制范围为 [052](keyframes/052-Y_shed_1.png)、[064](keyframes/064-Y_shed_2.png) 和 [076](keyframes/076-Y_shed_3.png) 的三撮浮毛。内置 ImageGen 使用 `precise-object-edit`，每次都随待编辑帧传入实际的 1544 × 1488 P0 参考。后两档同时传入上一档选定画板的 4× 图像。第二档的左、右墙面来自两次生成的选定区域。使用 Phase 7.6 原生关键帧为底板，沿墙面小区边界处理接缝，将生成结果限制在毛束和擦除旧毛束所需的区域。仓鼠、霜色、腹毛与三处局部编辑之外的灯光直接沿用底板像素。

## 画面检查

将 P0 与 f052、f064、f076 并排查看，在 386 × 372 原生尺寸和 534 × 485 成片尺寸检查毛束、书堆与瓶口。f052 两撮较大的灰毛约 50 原生像素高，小撮约 25 像素长，彩铅毛丝沿轮廓散开。f064 保留两大一小的尺度，毛梢更松、色调更浅。f076 仍可看见三处淡银散丝，f086 完全消失。查看的毛束与书堆、玻璃器皿及画边留有间隙。

毛束中心和透明感按画面估读。第二档三撮有向外位移，部分位移短于目标 18–25 原生像素。末档向外余量较小，尤其右下，短于目标 6–10 原生像素。约 50% 和 18–22% 为绘制目标。

## 像素与播放

- 保持 `TRACK` 的原有线性结尾。APNG 以 `xMidYMin slice` 导出 534 × 485、138 帧、30 fps、每帧 1/30 秒、总长 4.600 秒、`loop=0`，全部解码帧与渲染逐像素一致。
- 全部 138 帧的 `PROTECTED` 静态道具与 P0 逐像素一致。000–043 的 `calm_wall` 与开场一致，044–091 的 `rigid_core` 与年轻闭眼帧一致。Phase 7.6 的 104 张非脱毛 APNG 帧、12 张非脱毛关键帧及 8 张复用源画板均原样保留。
- MP4 通过 `libx264 -crf 16 -pix_fmt yuv444p -movflags +faststart` 导出。ffprobe 核实 H.264、yuv444p、534 × 485、30 fps、138 帧及 4.600 秒。
- `FROST_ZONE` 相对年轻闭眼帧的平均 RGB 绝对差按 f044 → f052 → f064 → f076 严格递减，为 **29.290 > 24.667 > 24.244 > 7.046**，与 Phase 7.6 相同。

| 画板 | 左侧 R−B | 右侧 R−B | 奶油腹部 R−B | 腹部灰斑像素 |
| --- | ---: | ---: | ---: | ---: |
| `Y_aged_start` | 131.563 | 185.275 | 48.421 | 0 |
| `Y_aged_lower_out` | 152.629 | 205.973 | 45.580 | 0 |
| `Y_rejuv_0` | 155.552 | 200.051 | 44.405 | 0 |

Chrome 158.0.8127.36 在 534 × 485、DPR 1 下播放。156 张 APNG 截图与解码帧逐像素一致，覆盖 3 个完整循环，静态道具漂移为 0 像素。MP4 自然播放至 4.600 秒并结束。

| 文件 | 字节 |
| --- | ---: |
| `loop.png` | 4,550,066 |
| `preview.mp4` | 600,712 |
| `key-moments.jpg` | 2,242,429 |
| `source/Y_shed_1.png` | 287,448 |
| `source/Y_shed_2.png` | 284,748 |
| `source/Y_shed_3.png` | 299,696 |

## 内置 ImageGen 提示词

### Y_shed_1

> Use case: precise-object-edit. Retouch image 1, the exact full-bleed animation plate. Image 2 is P0, the scale, silhouette and feathery colored-pencil strand reference for the three floating tufts only. Image 3 is the previous edit, a fur texture guide whose tufts run a little large and wide. Edit only image 1's three original little moons, replacing them with thick, finely feathered detached ash-grey fur clumps of P0 scale. Borrow only the three detached wall tuft silhouettes and textured irregular parallel strands from image 2. Preserve every other pixel possible from image 1, notably the hamster and its frost, paws, flask, coat, cream belly, glow, title and props. In final image expressed as normalized 386×372 coordinates, place the left tuft center at (61,176), ink bounding box approximately x=44–78 y=152–199. Make a full C-shaped tuft with feathery bulk along the full left backbone; keep the small original moon position covered or erased. Upper-right center (330,196), elongated slightly more vertical than image 3, fit its full brushy outline into approximately x=310–350 y=174–217. Lower-right center (318,236), x=305–332 y=225–245, short diagonally sweeping fur tuft. Leave clean gaps to books, glass and hamster at all points. No extra hair, effects or residual moons. Match the frame edge to edge and use Image 1's lighting.

### Y_shed_2 · 左侧

> Use case: precise-object-edit. Paint the three full-size drifting gray fur tufts on Image 1, the clean golden hamster keyframe to preserve. Image 2 shows the same tufts one moment earlier. Image 3 is P0's original full fluffy colored-pencil brushwork and scale. Image 4 is a placement-only guide with three cyan boxes. Fill each box almost edge-to-edge with the corresponding softly frayed bundle of dozens of long fine hairs, using the proportions of image 2. The boxes locate the OUTERMOST strand tips, never appear in the output, and must be matched accurately. The left box must have a wide full 48-native-pixel-high C-shaped fluffy feathered bundle, almost as high as the box and almost its full width. The right upper box gets a broad slightly upright feathery tuft, and the little right lower box gets a smaller diagonally sweeping tuft clear of the green bottle. Use long pencil hair lines and ragged fringes with about 50% of the gray contrast from image 2 and a few pinpoint golden edges. Preserve the full fluffy dimensions, so the effect is made with translucency and freely separating strands, never by downsizing the silhouette. Completely erase all three original hard tiny moons in image 1. Preserve image 1's exact original framing, hamster, crown frost, coat, face, cap, paws, flask, wall and golden lights, props and title. Only the three painted fur areas may change. No cyan shapes or guides in final. Return the full aligned plate.

### Y_shed_2 · 右侧两撮

> Use case: precise-object-edit. Edit Image 1 only. Images 2 and 3 define the previous frame's feathered shapes and P0 size respectively. This is a spatial move: place all three shed tufts clearly farther from the character than in image 2. Critical exact positions on the 1544×1488 target: left centroid x=148, y=680 (9.6% from LEFT, ABOVE the topmost book's left corner, with all ink between x=68 and 223); upper-right centroid x=1426, y=768 (118 px from RIGHT, ink between x=1330 and 1517, keep fully in frame and visibly near the wall's right edge); lower-right centroid x=1344, y=925 (200 px from RIGHT, just ABOVE-LEFT of the upper-left edge of the tall green bottle cork, with a clear gap to the cork). In image 2 the tufts are notably closer to the hamster. Do not keep those old locations. Make the orientation of the upper-right tuft more upright so it fits near the right edge at full length. Fully replace Image 1's three hard little moons. Copy the feathered bulk and strand shapes from Image 2 and P0, two large tufts about 45–48 native pixels tip-to-tip and the little one about 26 native pixels. Tousled silver hair, color pencil, with roughly half the opacity and some loosely separating tips with subtle gold pinpricks. Keep Image 1's exact hamster, coat, grey crown streaks, belly, cap, eyes, paws, flask, wall glow and props pixel-aligned. Do not pick up any other details from the reference images. Only those three hair edits. No tuft may touch the book, hamster, bottle or edge. Return complete image 1 with original framing.

### Y_shed_3

> Use case: precise-object-edit. Image 1 is the complete bright colored-pencil hamster keyframe to preserve absolutely, especially hamster, young coat, clean cream belly, title, bottle, books, cap and bright existing golden stars. Replace only the three original little silver moons. Image 2 is the prior stage from which the full feathered tufts drift outward. Image 3 is original P0 for the true long irregular feathered strands. Image 4 is a location-only guide: put the outermost strands in its cyan boxes, then leave no cyan at all. Paint three long ghostly wispy silvery fur impressions matching image 2's original lengths, with widely separated very fine pencil strands, overall about 20% contrast, disintegrating into a few faint gold pinpoints. Left reaches a little nearer the LEFT canvas edge than in image 2. Upper right reaches nearly to the RIGHT edge but keeps a clear margin. Lower right is distinctly farther RIGHT than in image 2, just above and left of the standing bottle cap; hair should not touch the cork. The little one is centered at native x=344 and y=228, and the long upper feather is centered at x=365 and y=182–188. Leave clear space between all hair tips and each prop and edge. No solid strokes or little hard crescents. Keep the same frame proportions, full-bleed composition, and everything in image 1 outside the three wall locations.
