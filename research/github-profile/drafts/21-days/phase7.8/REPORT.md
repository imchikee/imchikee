# Phase 7.8 · 第七幕「灰霜渐褪」

[MP4 预览](preview.mp4) · [无损 APNG](loop.png) · [12 格动作对照](key-moments.jpg) · [构建脚本](build.py)

三撮灰毛从上颊两侧向下掉落，经过一次轻微翻转后散成淡银毛丝。三档均使用内置 ImageGen 的 `precise-object-edit`，直接以 Phase 7.7 的 f086 年轻帧为主图。输入参考均为 1544 × 1488 的 4× 图像，第二、三档只借前一档的毛丝形状和长度。构建时复用年轻帧的下半身和固定部位像素，保留生成的局部冠霜、毛束与灯光。Phase 7.6 的 8 张复用源画板经逐字节比较一致。

原有 f039 收瓶帧的右下侧腹也超过阈值（R/G 2.117，Blue 31.99）。Phase 7.8 构建仅在该侧腹以羽化蒙版提高绿、蓝两个通道，输出测得 1.944 / 48.99。与 Phase 7.7 对比，成片的差异限于 f039–043 和 f052–085，其余 99 张 APNG 帧逐像素一致。

## 毛束轨迹

以 f086 的无毛束墙面为参考，在三处墙面窗口内分离较暗、较低色度的银毛像素，计算其非加权 `(x, y)` 均值。守卫要求每撮毛每一步至少下落 12 个原生像素。成片使用实测构图，实际中心与分镜标注存在数像素偏差。

| 毛束 | f052 | f064 | f076 | 两步下落量 |
| --- | --- | --- | --- | --- |
| 左 | (62.6, 147.4) | (54.2, 172.2) | (44.9, 193.6) | +24.8 / +21.4 |
| 右上 | (332.7, 155.1) | (334.4, 181.0) | (343.3, 202.4) | +25.9 / +21.4 |
| 右下 | (322.3, 194.9) | (323.7, 218.3) | (329.0, 242.9) | +23.4 / +24.6 |

以 386 × 372 原生尺寸查看 [f052](keyframes/052-Y_shed_1.png)、[f064](keyframes/064-Y_shed_2.png)、[f076](keyframes/076-Y_shed_3.png) 及 12 格对照。前两档可见两撮长而蓬松的彩铅毛束和一撮较短的斜毛束，末档左侧近水平散开并留在书脊上方，右下毛丝在瓶口左侧。三档均能看出下落与变淡，未见书堆或玻璃器皿遮挡、蒙版接缝、帽子或脸部及手持烧瓶的抖动。软金橘色与开场及年轻帧衔接，未见脱毛帧发红。

`FROST_ZONE` 相对 f086 的平均 RGB 绝对差依次为 **29.290 > 19.567 > 13.563 > 5.757 ≥ 0**。这是画面差异指标。绘制时霜量、毛束透明感和灯光百分比为视觉目标。

## 橘色护栏

每格为 R/G、平均 Blue。构建覆盖全部 11 个独立画面，对应 138 张成片帧。右下侧腹上限为 2.02，Blue 下限为 42。右上颊上限为 1.42，Blue 下限为 110。

| 画板 | 左侧腹 | 右下侧腹 | 左颊 | 右上颊 |
| --- | ---: | ---: | ---: | ---: |
| `Y_aged_start` | 1.326 / 119.45 | 1.822 / 52.93 | 1.472 / 88.35 | 1.235 / 150.64 |
| `Y_aged_gulp_in` | 1.354 / 116.79 | 1.916 / 46.30 | 1.531 / 82.75 | 1.278 / 143.11 |
| `Y_aged_gulp` | 1.345 / 114.35 | 1.887 / 44.40 | 1.522 / 78.74 | 1.248 / 150.19 |
| `Y_aged_lower_in` | 1.304 / 125.07 | 1.926 / 47.50 | 0.999 / 139.81 | 1.235 / 153.59 |
| `Y_aged_lower_out` | 1.414 / 98.60 | 1.944 / 48.99 | 1.341 / 120.04 | 1.335 / 125.46 |
| `Y_rejuv_0` | 1.457 / 95.76 | 1.861 / 48.11 | 1.273 / 136.39 | 1.349 / 124.89 |
| `Y_shed_1` | 1.371 / 121.00 | 1.949 / 54.63 | 1.248 / 141.13 | 1.338 / 127.08 |
| `Y_shed_2` | 1.371 / 121.00 | 1.949 / 54.63 | 1.238 / 144.57 | 1.342 / 125.49 |
| `Y_shed_3` | 1.371 / 121.00 | 1.949 / 54.63 | 1.230 / 145.10 | 1.345 / 125.23 |
| `Y_young_joy` | 1.371 / 121.00 | 1.949 / 54.63 | 1.216 / 148.24 | 1.324 / 129.36 |
| `Y_young` | 1.371 / 121.00 | 1.949 / 54.63 | 1.216 / 148.17 | 1.324 / 129.36 |

## 像素、导出与播放

- `PROTECTED` 在全部 138 帧与 P0 逐像素一致。f000–043 的 `calm_wall` 和 f044–091 的 `rigid_core` 均为 0 像素漂移。保留原有线性结尾和 15 张原生关键帧。
- APNG 使用 `xMidYMin slice`，尺寸 534 × 485，138 帧，30 fps，每帧 1/30 秒，时长 4.600 秒，`loop=0`。解码后的每一帧与导出前渲染逐像素一致。
- ffprobe 核实 MP4 为 H.264、yuv444p、534 × 485、30 fps、138 帧及 4.600 秒。
- Chrome 158.0.8127.36 在 534 × 485、DPR 1 下播放。157 张截图均与无损 APNG 解码帧逐像素一致，覆盖全部 11 个画面及 3 个完整掉毛序列。MP4 自然播放至 4.600 秒并触发结束事件。

| 文件 | 字节 |
| --- | ---: |
| `loop.png` | 4,584,660 |
| `preview.mp4` | 545,195 |
| `key-moments.jpg` | 2,256,565 |
| `source/Y_shed_1.png` | 303,267 |
| `source/Y_shed_2.png` | 291,020 |
| `source/Y_shed_3.png` | 296,381 |
| `keyframes/052-Y_shed_1.png` | 302,381 |
| `keyframes/064-Y_shed_2.png` | 295,140 |
| `keyframes/076-Y_shed_3.png` | 297,241 |

## 选用画板的内置 ImageGen 提示词

### Y_shed_1

> Use case: precise-object-edit. Edit image 1, a full-bleed 1544 × 1488 colored-pencil animation keyframe. Keep its exact framing, hamster silhouette and pose, soft golden-orange un-frosted fur, cap, ears, face, held flask, lower body, cream belly and all props. In image 4, the three cyan placement rectangles indicate EXACTLY where to paint three detached full-scale dense gray fur tufts; the rectangles are position guides only and must be absent in output. Render the LEFT tuft unusually HIGH at the level of his eyes, in the left box (at x 16.6%, y 39.2%, well above books); the HIGH right tuft at x 84%, y 41%, beside the right ear; the small lower right tuft at x 82%, y 53%, next to the orange cheek. Fill these BOXES exactly, nowhere else. The fine densely packed yet fraying silver-grey strands, bulk and scale match the three tufts of image 3 (P0), but use only image 4's high placement. Leave visible gaps from character and props. Use image 2 for crown/shoulder frost (half its density, blending into the soft original orange) and to restrain the golden wall glow to 45% of the way from image 2 to image 1: less bright glow, fewer softer sparkles. No red or fiery saturation, preserve the exact un-frosted body palette of image 1. Only change the three tufts, local crown/shoulder frost and the intensity of the glow.

### Y_shed_2

> Use case: precise-object-edit. Image 1 is the exact aligned 1544 × 1488 edit target, and its soft warm golden-amber-orange hamster body is the palette to preserve absolutely, including its entire lower half, cream belly and outline. Image 2 is the prior stage and supplies the 3 feathery tuft textures and lengths ONLY. Image 3 is a coordinate guide. Put a gray pencil tuft in EACH cyan box on image 3 precisely, without any cyan in output, no other tufts. In native 386 × 372 units, these exact centers are left (56,174), upper right (334,184), lower right (324,224). Each has dropped straight DOWN 28–32 px since image 2. Keep all their feathery long hairs and brushy edges at full size; two long tufts at 44 native pixels and one near 25 pixels tip to tip. Loosen and lighten the dense gray strand bundles to about 50% intensity, tilt the left tuft by 15–20 degrees in a gentle flutter and add sparse tiny warm golden pinpricks as their feathery strands come apart. Keep them clear of the books, bottle, hamster, and walls' edges. Remove prior tufts at old positions if visible. Use image 1's exact framing, silhouette, hue, fur palette, belly, cap, ears, eyes, face, flask or props. Introduce only a very faint hint of cool pale-silver crown/temple/upper shoulder frost (just 20% of the original severe frost; less than image 2), and soften the luminous gold wall glow to about 75% of image 1. Return the complete full-bleed frame. Zero red tint, zero saturation increase.

### Y_shed_3

> Use case: precise-object-edit. Put exactly three scattered ghostly silvery colored-pencil wisps in image 1, keeping its exact full-bleed framing and absolutely preserving the whole hamster, its soft golden-orange color and all other details. Image 2 is previous-stage tuft shape ONLY. Image 3 gives placement boxes that must fully contain every fur tip and must be removed from the output. Precise local placement is the chief goal. Left centered native x=50, y=190, fill the cyan box with thin almost-horizontal arcs and soft sparse strands from x=31 to x=70 between y=181 and y=199. Raise every left hair tip above the top of the books, favor y=187–193. The upper-right wisp is centered native x=340 y=210, 40–44 px feathery translucent tip-to-tip contained inside the upper right box. Place its bulk at the BOTTOM of that box around native y=213 so it reads clearly further DOWN than the previous stage. The small lower-right wisp centered native x=328 y=242 fits fully in the lower-right box and lies clearly left of the glass bottle. All three wisps are now in the last few moments of dissolving into only light gray-cream long wispy traces and a few gold pinpricks, a fifth of the darker first tuft, always with a clear gap between them and books, hamster, shelf or bottles. Entire background and lighting follow image 1 with 90% intensity, crown is clean and warm. Forbid reddish-orange fur. Exact spatial alignment and exact old palette everywhere else.
