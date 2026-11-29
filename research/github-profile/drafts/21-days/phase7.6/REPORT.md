# Phase 7.6 · 第七幕「灰霜渐褪」

用户批准的暖橙开场画板与开场对照图保留原件。整段动画为本阶段独立验收稿。

[MP4 预览](preview.mp4) · [无损 APNG](loop.png) · [12 格动作对照](key-moments.jpg) · [构建脚本](build.py)

## 素材与时间轴

用内置 ImageGen 的 `precise-object-edit` 绘制 8 张新画板。输入按 4× 放大至 1544 × 1488，构建用 P0 的标题、架子、书脊、瓶盖与笔记本锚点配准回 386 × 372。全部画板的最优全局缩放偏移和 XY 平移为零。`Y_young.png` 与 `Y_young_joy.png` 是 Phase 7.1 源文件的逐字节副本。

开场源文件 `source/Y_aged_start.png` 的 SHA-256 为 `905f3745d76a5465e9e88c73eaf6ce8c14afa4ca1a21c75a4da3520d9521d736`。构建复用已批准开场帧的像素，并保留 `keyframes/000-Y_aged_start.png` 文件原字节。

| 帧区间 | 画板 |
| --- | --- |
| 000–009 | `Y_aged_start` |
| 010–013 | `Y_aged_gulp_in` |
| 014–029 | `Y_aged_gulp` |
| 030–033 | `Y_aged_gulp_in` |
| 034–038 | `Y_aged_lower_in` |
| 039–043 | `Y_aged_lower_out` |
| 044–051 | `Y_rejuv_0` |
| 052–063 | `Y_shed_1` |
| 064–075 | `Y_shed_2` |
| 076–085 | `Y_shed_3` |
| 086–091 | `Y_young_joy` |
| 092–115 | `Y_young` |
| 116–124 | `Y_young_joy` |
| 125–137 | `Y_young` |

## 像素验证

- 标题、书堆、玻璃器皿、桌面和右上架植物蒙版内，138 帧均与 P0 逐像素一致。000–043 帧的角色动作包络外墙面锁定至开场，044–091 帧的帽子、耳朵、五官、握瓶爪与右爪蒙版内部锁定至年轻闭眼帧。
- 以 `xMidYMin slice` 导出 534 × 485。APNG 为无损 RGB，解码的 138 帧全部与源渲染逐像素一致。每帧时长为 1/30 秒，总时长 4.600 秒，`loop=0`。MP4 用 `libx264 -crf 16 -pix_fmt yuv444p -movflags +faststart` 导出，`ffprobe` 确认画幅、编码、30 fps、138 帧和 4.600 秒。
- `FROST_ZONE` 包含冠部、两侧鬓角和上肩，并排除锁定特征。相对年轻闭眼帧的平均 RGB 绝对差按 044 → 052 → 064 → 076 递减，结果为 **29.290 > 24.667 > 24.244 > 7.046**。百分比是绘制目标，RGB 差同时受纸面纹理及光照影响。

| 画板 | 左侧 R−B | 右侧 R−B | 奶油腹部 R−B | 灰斑像素 |
| --- | ---: | ---: | ---: | ---: |
| `Y_aged_start` | 131.563 | 185.275 | 48.421 | 0 |
| `Y_aged_lower_out` | 152.629 | 205.973 | 45.580 | 0 |
| `Y_rejuv_0` | 155.552 | 200.051 | 44.405 | 0 |

两侧暖橙取样均值门限为 100。奶油色取样位于下腹，避开开场原画天然较淡的正中央高光，均值门限为 38。腹部灰斑单独在排除药瓶的可见腹毛区检测。

## 画面与播放

检查了 12 格对照和 f039、f044、f052、f064、f076 原尺寸图。饮用和落瓶过程保留暖橙侧毛、干净的奶油腹毛，银霜集中在前额、鬓角和上肩。f044 仅有轻微金光，f052 才出现三撮离体银毛。三撮毛束随后向外移并逐渐变淡，在 f086 消失，金色光晕逐档增强。帽子、脸部及低位药瓶在锁定区未见跳动，检查的画面未见明显蒙版接缝或毛束压住书堆及玻璃器皿。

毛束位置由 ImageGen 落笔，部分中心比目标坐标偏低。末档左右上方两缕的垂直偏差约 14 原生像素，右下毛束的横向位移主要发生在最后一档。掉毛和退霜阶段按指定帧数切换。

Chrome 158.0.8127.36 以 534 × 485、DPR 1 播放。捕获的 152 张 APNG 截图均与解码帧逐像素一致，覆盖三个完整循环。MP4 在 Chrome 自然播至 4.600 秒并结束。

| 文件 | 字节 |
| --- | ---: |
| `loop.png` | 4,536,728 |
| `preview.mp4` | 594,988 |
| `key-moments.jpg` | 2,234,159 |

## ImageGen 提示词

### Y_aged_gulp_in

> Use case: precise-object-edit. Single full-bleed animation keyframe for a colored-pencil and watercolor scene. Preserve the precise framing and positions of all lab props (title lettering, books, glassware, desktop and shelf plants). Match the aged reference exactly: warm golden-orange flanks and lower cheeks, clean warm cream belly, silver-grey fine frosted pencil streaks ONLY below the green cap on the forehead/crown, on the temples/upper outer cheeks and upper shoulders. Preserve the clean warm cream belly throughout, with zero grey blotches. No detached hairs. Match reference canvas and framing edge to edge. Edit image 1 (approved aging and calm lab wall). Image 2 is only the flask and head pose guide. Tip the flask base up about 5 native pixels (20 input pixels), with a slightly lower blue liquid level; slight anticipation tilt. Preserve everything else in image 1. Calm cozy lab wall, zero magic effects.

### Y_aged_gulp

> Use case: precise-object-edit. Single full-bleed animation keyframe for a colored-pencil and watercolor scene. Preserve the precise framing and positions of all lab props (title lettering, books, glassware, desktop and shelf plants). Match the aged reference exactly: warm golden-orange flanks and lower cheeks, clean warm cream belly, silver-grey fine frosted pencil streaks ONLY below the green cap on the forehead/crown, on the temples/upper outer cheeks and upper shoulders. Preserve the clean warm cream belly throughout, with zero grey blotches. No detached hairs. Match reference canvas and framing edge to edge. Edit image 1 (approved aging and calm lab wall). Image 2 is only the gulp pose guide. Tip flask base up about 12 native pixels (48 input pixels), with noticeably less blue liquid and a hearty happy gulp, cheeks puffed in swallowing. Preserve everything else in image 1. Calm cozy lab wall, zero magic effects.

### Y_aged_lower_in

> Use case: precise-object-edit. Single full-bleed animation keyframe for a colored-pencil and watercolor scene. Preserve the precise framing and positions of all lab props (title lettering, books, glassware, desktop and shelf plants). Match the aged reference exactly: warm golden-orange flanks and lower cheeks, clean warm cream belly, silver-grey fine frosted pencil streaks ONLY below the green cap on the forehead/crown, on the temples/upper outer cheeks and upper shoulders. Preserve the clean warm cream belly throughout, with zero grey blotches. No detached hairs. Match reference canvas and framing edge to edge. Edit image 1 for the exact raised mid-lowering blue flask, paw grip, happy closed ^^ eyes, smile, green cap and pink ears. Replace the magic wall with the calm cozy wall of image 2. Use image 2's aged coat and clean belly. Remove every floating hair and glow.

### Y_aged_lower_out

> Use case: precise-object-edit. Single full-bleed animation keyframe for a colored-pencil and watercolor scene. Preserve the precise framing and positions of all lab props (title lettering, books, glassware, desktop and shelf plants). Match the aged reference exactly: warm golden-orange flanks and lower cheeks, clean warm cream belly, silver-grey fine frosted pencil streaks ONLY below the green cap on the forehead/crown, on the temples/upper outer cheeks and upper shoulders. Preserve the clean warm cream belly throughout, with zero grey blotches. No detached hairs. Match reference canvas and framing edge to edge. Edit image 1 for the exact near-settled lowering flask placement, paw grip, happy closed ^^ eyes, smile, cap and ears. Replace the magic wall with the calm cozy wall of image 2. Use image 2's aged coat and clean belly. Remove every floating hair and glow.

### Y_rejuv_0

> Use case: precise-object-edit. Single full-bleed animation keyframe for a colored-pencil and watercolor scene. Preserve the precise framing and positions of all lab props (title lettering, books, glassware, desktop and shelf plants). Match the aged reference exactly: warm golden-orange flanks and lower cheeks, clean warm cream belly, silver-grey fine frosted pencil streaks ONLY below the green cap on the forehead/crown, on the temples/upper outer cheeks and upper shoulders. Preserve the clean warm cream belly throughout, with zero grey blotches. No detached hairs. Match reference canvas and framing edge to edge. Edit image 1, the locked settled closed-eye smiling young pose. Keep the exact head and body outlines, green cap, pink ears, closed ^^ eyes, nose, smile, paws and lowered blue flask pixel aligned. Repaint the fur with image 2's full localized aged frost and replace the bright wall with image 2's calm wall. Keep the cream belly spotless. Add only the earliest subtle warm golden shimmer near the silhouette with three or four tiny sparkles. Zero floating hairs.

### Y_shed_1 · 画板

> Use case: precise-object-edit. Edit image 1 only as the base. Image 2 is the eventual peak and a pose reference. Preserve image 1 framing, colored-pencil texture, exact hamster outline, cap, ears, closed eyes, smile, paws, flask, cream belly and all props. Make the halfway point in age and light: retain about 55–60% of the visible pencil frost on the crown, temples and upper shoulders, leaving lower cheeks and flanks orange. Keep the calm tan watercolor wall clearly visible, gently warm the halo close to the silhouette, and add only a few restrained gilded pencil swirls and tiny stars. No large question-mark shapes or large stars. The wall should remain more like image 1 than like image 2 at the margins. Paint exactly three distinct, compact, finely-stranded C-shaped neutral silver-grey tufts, about 18×14 native px, silver graphite curls with dark roots and pale strand tips, visibly separate from the hamster and clear of props. Relative canvas coordinates are important: LEFT at x=17.1%, y=47.0% (well above the top book, midway up left cheek); UPPER RIGHT at x=83.4%, y=52.7% (next to cheek); LOWER RIGHT at x=80.8%, y=63.4% (above and well left of the tall bottle cap). On a 1544×1488 reference the centers are (264,700), (1288,784), (1248,944). All three tufts must be legible clumps, not dashes. Cream belly stays entirely clean. Keep composition pixel-aligned, full-bleed.

### Y_shed_1 · 退霜修订

> Use case: precise-object-edit. Edit ONLY the color and density of the pale silvery pencil hatching on the hamster's upper head and shoulders in image 1. Image 2 shows the target young orange color. Clearly change roughly HALF of that silvery hatching back to the gold-orange tone of image 2: behind the left temple, along the right cheek just below the ear, and on both upper shoulders show warm orange ground with intermittent silver hairs. On the forehead under the cap keep a slim visibly grey streaked central crown, with the grey fading much earlier into orange on each side. The silver should be a loose mixture of orange and grey, not a broad opaque band. This is the distinct middle age in an animation, visibly warmer on the crown than image 1, visibly more silver than image 2. Preserve EVERY other part of image 1 verbatim, including the silhouette, cap, ears, eyes, nose, mouth, flask, both paws, clean cream belly, hand-painted tan and golden watercolor wall, glow, tiny light swirls, exactly the three existing detached curled tufts in their current wall positions, and the title, shelf, desk, books and glass. Same composition and full-bleed framing. Only repaint the coat along the upper crown and shoulders.

### Y_shed_2

> Use case: precise-object-edit. Edit image 1, the intermediate shedding frame. Image 2 is the final young pose and peak brightness reference. Keep the outline, cap, ears, closed eyes, nose, smile, lowered flask, both paws, clean cream belly and all props aligned exactly as in image 1. Same full-bleed framing, colored pencil and watercolor paper. Restore vibrant orange color to almost all remaining silvery frost beneath the cap and on the temples and shoulders; residual frosting should read only as a few faint pale silver hairs, 18–20% of the original frost. Do not add grey on the cream belly. Add a warmer and brighter golden watercolor halo behind the head and around the flanks, with a few painted gold swirls and stars, about 75% as bright as image 2. Remove the three existing grey wall tufts and redraw those same little C curls as soft silver pencil wisps, half as dense as before, with tiny golden fraying tips. Precisely place them at the following wall positions: LEFT at x=10% of canvas width and y=46% of height, immediately LEFT of its former location and only a little higher, in the band between the smiling mouth and the lowered flask rim. UPPER RIGHT near x=92% and y=52%, directly RIGHT of its former location and only slightly higher, actually level with the glass flask’s neck, WAY BELOW the right ear. LOWER RIGHT near x=86.5% and y=62%, farther right than its previous position and barely higher, level with the lower part of the held flask and just above-left of the standing bottle stopper. Respect this vertical staggering, never put a silver tuft near the ears or above the mouth. The native centers are near (38,170), (354,192), (334,232), equal to (152,680), (1416,768), (1336,928) at 4x. Each is a small recognizably curved group of fine strands. Keep old locations empty and all three new tufts visible in open wall with no contact with books, hamster, or glass.

### Y_shed_3

> Use case: precise-object-edit. Start with image 1, the original luminous finished orange hamster. Preserve its composition and color and every other detail. Image 2 shows the prior tufts only to convey the fine arcing hair texture. In this frame add three small barely visible silver arc wisps with gold-flecked tips in the upper parts of the wall corridors, each thinner and smaller than previous frame, the last 15–20% hair. Their exact placement matters: (1) LEFT, close to the very left edge halfway vertically between the hamster's little brown nose and its held flask mouth, across the built-in left shelf surface, about 40 native pixels HIGH ABOVE the top of the book stack. Put it about one small left-ear width from the left edge, around 7.3% across and 44.6% down; (2) UPPER RIGHT, near the far right border, at the height of the OPENING/RIM of the held blue flask, around 94.3% across and 50.5% down, four dozen native pixels ABOVE the standing bottle stopper; (3) LOWER RIGHT, directly above and a little LEFT of the stopper of the standing green bottle near the lower right, leave a distinct gap of 10 native pixels ABOVE the stopper's horizontal top edge, at 88.6% across and 61.8% down. Centers (28,166), (364,188), (342,230) on native 386x372 or (112,664), (1456,752), (1368,920) at four times size. The previous frame is NOT the base: use image 1 and keep the spotless young orange crown, shoulders and warm cream belly, fixed cap, eyes, paws and flask. Keep the glowing hand-painted stars and swirls, title and props exactly where they already are. No extra marks or hairs.
