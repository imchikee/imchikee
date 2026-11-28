# Phase 6.1 · Study biology.

第六幕动作原型基于 `work/profile-development` 的 `57cb3f253571eebf963d1cf9724d604632e0782f`。视觉验收待用户确认。

## 原画与取景

`P0` 来自 `hamster-aged-panels-v2.png` 右格，沿用 `story.js` 的第六幕 `aged: true`、`viewBox="965 3 893 839"` 和 4.5 秒。上方为标题，左边六本教材，右边墙上是 DNA 双螺旋海报、挂画和盆栽。黑色目镜挡住仓鼠远眼，奶油色小爪扶在调焦旋钮下方。试管架、蜡烛、烧瓶和培养皿围住木桌前景。

关键帧保留原生 893 × 839。`xMidYMin slice` 以原画宽度填满 534 × 485，锁定顶部，裁去底部约 27.942 原生像素。

## 动作节奏

| 帧（含首尾） | 姿势 | 画面 |
| --- | --- | --- |
| 000–013 | `P0` | 专注贴近目镜 |
| 014–017 | `B_focus_in` | 轻凑近，指尖开始调整 |
| 018–043 | `B_focus` | 微调焦距，维持观察 |
| 044–047 | `B_focus_in` | 收回微调姿势 |
| 048–051 | `P0` | 看清后短停 |
| 052–055 | `B_lift_in` | 稍抬脸，近眼张开，远眼在目镜后露出一小部分 |
| 056–081 | `B_eureka` | 双眼睁开，小嘴惊喜一笑 |
| 082–088 | `B_eureka_smile` | 满意轻点，双眼呈弯月 |
| 089–101 | `B_eureka` | 睁眼再确认 |
| 102–106 | `B_lift_in` | 回凑近目镜 |
| 107–134 | `P0` | 恢复观察，接到下一轮 |

## 配准与遮罩

每张内置 ImageGen `precise-object-edit` 原件均重绘完整角色姿势。首张参考是原生裁区内 `(218, 178, 787, 695)` 的 569 × 517 局部。配准比较书脊、墙板、DNA 海报、显微镜机身和玻璃器材的静态边缘，以同一缩放和平移将整张原件放回自然坐标。采用的五张原件额外缩放均为 0%，横向位移 0 像素，纵向位移 +1 像素。

依原画轮廓描出帽檐、脸部、面颊和前爪可动区域，留住帽冠、耳缘和下半身。在遮罩边界内侧对空间接缝羽化。独立的硬遮挡描线覆盖显微镜本体、黑色目镜、载物台、左侧书堆、试管架、蜡烛、烧瓶和培养皿。其余画面包括标题、墙面和木桌均来自 `P0`。输出缩放后再次将固定像素恢复为同尺寸的 `P0`，排除 Lanczos 滤波跨界。发现与笑眼使用 P0 的爪部接触轮廓，避免重绘轮廓和机身的硬接缝相交。各时间点直接选用一个完整合成姿势，帧间直接切换。

## ImageGen 原件与提示词

`source/` 保留最终采用文件的逐字节副本。原件位于 `~/.codex/generated_images/01a222ca-4c04-77e0-b616-2828e13cebc3/`。

| 仓库副本 | 原始文件名 |
| --- | --- |
| `source/focus_in.png` | `exec-5ef162b2-ad3a-4349-b3bd-c483d0c736b9.png` |
| `source/focus.png` | `exec-20c19fdc-106a-4f17-bf70-5dcbf462d262.png` |
| `source/lift_in.png` | `exec-8215637b-9933-4dd0-964f-3d5de9269b64.png` |
| `source/eureka.png` | `exec-305f8222-1d51-4e7b-accb-a107b7a86a99.png` |
| `source/eureka_smile.png` | `exec-3968d534-80ce-4976-963b-3292b0654678.png` |

五张原件尺寸均为 1315 × 1196。调焦、调焦过渡和抬头过渡的第二张参考是完整 P0。笑眼的第二张参考是首轮笑眼草图 `exec-064d5107-fbcc-443b-a67e-31166fc20b33.png`。惊喜姿势的第二张参考是最终笑眼原件，用于让两个姿势的眼镜位置和抬头幅度连续。

<details>
<summary>五条最终提示词</summary>

### B_focus_in

```text
Use case: precise-object-edit. Image 1 is the exact 569 × 517 local crop to edit and return. Image 2 is the complete P0 panel for context. Return only one rendition of image 1, same exact crop edges and camera. Redraw the hamster as one coherent hand-drawn pose. Keep the same old round hamster, low and wide round cheeks, tiny pink nose, small rounded pink-interior ears precisely at the original silhouettes, dense silver-gray and white fur strokes on forehead and cheek with warm orange at shoulder and arm, cream muzzle, thin BLACK round spectacles same lens sizes, same green and cream baseball cap and same bill extending toward image-right. Trace the outer contours of the cap crown, ear silhouettes, cheeks and shoulder as closely as possible so the drawing composites seamlessly. Keep the colored-pencil crosshatching and paper grain and warm original lighting. Exact same microscope eyepiece, tube, stand, black focusing knob, stage and all background objects in original places. Keep the single original paw integrated with the arm.

Keep the entire outer silhouette and cap button pinned to the original outlines, including the ear tips. Match the older silver-gray powdering under the brim and up the cheek. In the input crop, specifically keep the hand silhouette centered at (317,407), roughly covering x283–348 and y376–444. The pink tips touch the same sloping edge of the microscope stand below the knob. Keep the shoulder and arm the same gray-brown-and-pale-warm-orange, and trace the original dark microscope contour next to the paw.

Pose: Show the tiniest movement toward the eyepiece, nose and round glasses 2 to 3 pixels closer. Same cramped closed near eye and the other eye hidden behind the eyepiece. The single pale pink cream original paw stays at exactly the same contact point; only its top little toe curls up no more than 2 pixels. Trace the old paw outline and exact arm angle for continuity with the unedited original.
```

### B_focus

```text
Use case: precise-object-edit. Image 1 is the exact 569 × 517 local crop to edit and return. Image 2 is the complete P0 panel for context. Return only one rendition of image 1, same exact crop edges and camera. Redraw the hamster as one coherent hand-drawn pose. Keep the same old round hamster, low and wide round cheeks, tiny pink nose, small rounded pink-interior ears precisely at the original silhouettes, dense silver-gray and white fur strokes on forehead and cheek with warm orange at shoulder and arm, cream muzzle, thin BLACK round spectacles same lens sizes, same green and cream baseball cap and same bill extending toward image-right. Trace the outer contours of the cap crown, ear silhouettes, cheeks and shoulder as closely as possible so the drawing composites seamlessly. Keep the colored-pencil crosshatching and paper grain and warm original lighting. Exact same microscope eyepiece, tube, stand, black focusing knob, stage and all background objects in original places. Keep the single original paw integrated with the arm.

Keep the entire outer silhouette and cap button pinned to the original outlines, including the ear tips. Match the older silver-gray powdering under the brim and up the cheek. In the input crop, specifically keep the hand silhouette centered at (317,407), roughly covering x283–348 and y376–444. The pink tips touch the same sloping edge of the microscope stand below the knob. Keep the shoulder and arm the same gray-brown-and-pale-warm-orange, and trace the original dark microscope contour next to the paw.

Pose: Only change posture slightly. The hamster leans an almost imperceptible 5 pixels toward the eyepiece. Keep the squeezed shut near eye and the other eye hidden behind the eyepiece. The single paw remains on the original sloping edge below the knob. Rotate its grip only within its original footprint by curling the uppermost digit up 4 pixels, as if very carefully micro-adjusting the scope. The bottom two digits remain in exactly the same places. Keep the original pale pink cream hand size, outer arm cuff of cream fur, and the original round spectacle rim width and black line. Keep the small teeth.
```

### B_lift_in

```text
Use case: precise-object-edit. Image 1 is the exact 569 × 517 local crop to edit and return. Image 2 is the complete P0 panel for context. Return only one rendition of image 1, same exact crop edges and camera. Redraw the hamster as one coherent hand-drawn pose. Keep the same old round hamster, low and wide round cheeks, tiny pink nose, small rounded pink-interior ears precisely at the original silhouettes, dense silver-gray and white fur strokes on forehead and cheek with warm orange at shoulder and arm, cream muzzle, thin BLACK round spectacles same lens sizes, same green and cream baseball cap and same bill extending toward image-right. Trace the outer contours of the cap crown, ear silhouettes, cheeks and shoulder as closely as possible so the drawing composites seamlessly. Keep the colored-pencil crosshatching and paper grain and warm original lighting. Exact same microscope eyepiece, tube, stand, black focusing knob, stage and all background objects in original places. Keep the single original paw integrated with the arm.

Pose: The hamster starts to gently pull its face a few pixels up and to image-left from the fixed eyepiece, nose around 7 pixels left and 6 up. With the same round head, cap bill tilted minutely up, both spectacles remain round and shift together. The existing near eye opens directly to a small complete dark brown oval with one tiny catchlight, no half-closed lids or sclera. Let just a glimpse of the now opening far dark eye become visible above the eyepiece inside its lens. Original little teeth, paw near the knob.
```

### B_eureka

```text
Use case: precise-object-edit. Image 1 is the exact 569 × 517 local crop to edit and return. Image 2 is the following pleased-nod pose for the character's head and frame placement. Image 1 is the unaltered original scene and trace reference. Return only one rendition of image 1, same exact crop edges and camera. Redraw the hamster as one coherent hand-drawn pose. Keep the same old round hamster, low and wide round cheeks, tiny pink nose, small rounded pink-interior ears precisely at the original silhouettes, dense silver-gray and white fur strokes on forehead and cheek with warm orange at shoulder and arm, cream muzzle, thin BLACK round spectacles same lens sizes, same green and cream baseball cap and same bill extending toward image-right. Trace the outer contours of the cap crown, ear silhouettes, cheeks and shoulder as closely as possible so the drawing composites seamlessly. Keep the colored-pencil crosshatching and paper grain and warm original lighting. Exact same microscope eyepiece, tube, stand, black focusing knob, stage and all background objects in original places. Keep the single original paw integrated with the arm.

Pose: immediately before the satisfied nod of image 2, the same hamster lifts off the eyepiece into a short young-at-heart discovery smile. Match the size and coordinates of both spectacle lenses from image 2 within a few pixels, with the whole face and the pink nose at most 3–4 original crop pixels HIGHER than image 2, not lower. In the 569×517 output crop, position the pink nose around (302,249) and the far-eye pupil well above the top of the eyepiece. Both round eyes unmistakably open, mostly deep dark brown with one tiny catchlight each, no white sclera. Keep original buck teeth in a small, gently open smile with a tiny visible dark interior. Preserve the original broad cream cheeks and elderly gray and white fur, ears fixed in position and cap brim to the right. Follow image 1 EXACTLY around the original cream-pink paw and sloping scope contact contour, with only an isolated tiny release of the top digit. This should match the face scale and uplifted placement of image 2 and the original tightly pinned paw and props of image 1.
```

### B_eureka_smile

```text
Use case: precise-object-edit. Image 1 is the exact 569 × 517 local crop to edit and return. Image 2 is the first smile draft. Match its two clearly visible upward arcs and its raised glasses expression, while using image 1 for exact background, outline and paw. Return only one rendition of image 1, same exact crop edges and camera. Redraw the hamster as one coherent hand-drawn pose. Keep the same old round hamster, low and wide round cheeks, tiny pink nose, small rounded pink-interior ears precisely at the original silhouettes, dense silver-gray and white fur strokes on forehead and cheek with warm orange at shoulder and arm, cream muzzle, thin BLACK round spectacles same lens sizes, same green and cream baseball cap and same bill extending toward image-right. Trace the outer contours of the cap crown, ear silhouettes, cheeks and shoulder as closely as possible so the drawing composites seamlessly. Keep the colored-pencil crosshatching and paper grain and warm original lighting. Exact same microscope eyepiece, tube, stand, black focusing knob, stage and all background objects in original places. Keep the single original paw integrated with the arm.

Pose: return a joyful tiny nod pose, still clearly separated from the black eyepiece as in image 2. BOTH crescent eyes must be clearly visible in full at once, as two rising rounded dark arcs ^^. At the native 569×517 crop scale the center of the near smile arc is around (257,252), and the far smile arc is around (366,225). The far arc MUST be fully above the black eyepiece, clear of its silhouette, with at least 8 pixels of cream forehead separating the arc from the top of the eyepiece. Lift and shift its thin round far spectacle lens with it. Put the pink nose at about (312,270) and a restrained pleased smile underneath with original little teeth. Keep the gray-white fur, head size, cream cheek contour and right-facing very dark green brim. Keep the original paw virtually stationary and trace both lower fingertips exactly as in image 1. Keep the full eyepiece exactly in its original position as in image 1. One complete drawn original crop.
```

</details>

## 自检结果

- 逐张对照 P0 与最终合成。保留灰白额毛、圆腮、圆框眼镜、朝右帽檐和原画耳缘。淘汰或重绘了帽冠与耳缘重影、调焦手爪位移过大及远眼弯月被目镜遮挡的版本。最终双眼从完整睁开直接切换为两道弯月。发现和笑眼阶段的小爪保留原画接触位，调焦阶段可见指尖轻移。表情换帧仍可见轻微的面颊排线变化。
- 原生与输出尺寸下所有姿势的遮罩外与硬保护区 RGB 差分均为 0 像素。第 0、134 帧与对应尺寸的 P0 逐像素一致。APNG 的 135 个解码帧逐帧匹配，延时均为 `1/30 s`，`loop=0`。FFprobe 确认 MP4 为 534 × 485、30 fps、135 帧、4.500 秒。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播 11.199 秒。110 张截图均与 APNG 里的一个姿势逐像素一致。逐张查看两轮的浏览器取样，调焦、抬头、睁眼、弯月笑眼和复位均按顺序出现。显微镜与桌面道具保持静止。

## 复现

在本目录运行 `python3 build.py`，需要 Pillow 和带 APNG、libx264 的 FFmpeg。脚本读取仓库原画和 `source/`，生成七张原生关键帧、无损 APNG、MP4 与每格 534 × 485 的对照图。
