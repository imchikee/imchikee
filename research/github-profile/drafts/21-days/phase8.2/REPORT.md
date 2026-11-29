# Phase 8.2 · Act 8「Go back.」

仓鼠拉下红杆、收爪蓄势，从地板跃向蓝色时间门，在门内缩小、消隐。浅青白水彩闪光过后，场景以空门和三根通量电容管继续转动收尾。第五秒的末帧仍是空门，供剪接进入第九幕。

P0 取自 `hamster-storyboard-v1.png` 的 `[435, 827, 817, 1199]`，原生尺寸 382 × 372。显示画面按 `xMidYMin slice` 取景，534 × 485，30 fps，共 150 帧、5.000 秒。

## 时间轴

| 帧（含首尾） | 起始时间 | 画面 |
|---|---:|---|
| 000–013 | 0.000 s | P0，抬爪等候 |
| 014–017 | 0.467 s | 拉杆过渡，启动每 6 帧换相 |
| 018–047 | 0.600 s | 拉杆到位，022 帧起每 4 帧换相 |
| 048–055 | 1.600 s | 收爪，露出杆轴，红球锁定 |
| 056–077 | 1.867 s | 下蹲蓄势，抬眼看向漩涡 |
| 078–086 | 2.600 s | 蹬地腾空，前爪伸向门内 |
| 087–095 | 2.900 s | 缩小，深入漩涡 |
| 096–102 | 3.200 s | 在亮芯附近进一步缩小并淡入蓝白笔触 |
| 103–111 | 3.433 s | 角色消失，柔和水彩闪光与管芯亮峰 |
| 112–149 | 3.733 s | 空门三个相位以 4 帧步长交替，管芯同步脉动 |

## 配准与合成

五张 Phase 8.1 原件按字节复用。八张新板由内置 ImageGen 使用 `precise-object-edit` 生成。编辑输入为 1528 × 1488，`source/` 保留 ImageGen 的输出原件。脚本按标题笔画、门框铆件、书脊及控制台边缘搜索缩放和平移，再以 Lanczos 采样回 382 × 372。静物沿用 P0，空场使用 `H_empty` 恢复原先被仓鼠挡住的墙、地面及门框。角色、门洞和三根管芯各自使用局部空间遮罩。门内的闪光、涡纹及角色边缘的青白光来自手绘原件。

第 018 帧红球和杆轴的可见部分取自 `H_pull_down`，图上中心约为原生坐标 (311, 238)。松爪后露出的杆轴取自以该帧为编辑目标的 `H_empty`。脚本对 018–149 帧锁定可见红球和杆轴的像素，并对 048–149 帧锁定已经露出的完整红杆区域。显示取景后也校验这些区域及受保护的静物，避免重采样引入差异。

运行 `python3 build.py` 可重新导出原生关键帧、12 格 `key-moments.jpg`、无损 `loop.png` 和 `preview.mp4`。MP4 使用 libx264、CRF 16、yuv444p 和 faststart。独立 APNG 按 loop=0 循环，接缝从空门末帧硬切到下一轮 P0。

## 验证结果

- 13 张素材的配准结果均为 `(缩放差 0%, dx 0 px, dy 0 px)`。5 张复用原件与 Phase 8.1 的对应文件逐字节一致。
- 原生第 000 帧与 P0 逐像素相同，显示首帧与同样取景的 P0 逐像素相同。全部 150 帧在静物保护区为 0 像素差。078–149 帧的露出墙面、地板及外拱与空场底板为 0 像素差。红杆锚定区完成原生与显示两套逐帧比较。
- 逐张查看 12 格显示画面及 056、078、087、096、103、112 六张原生帧。红球在松爪前后位置一致，画面始终只有一个红球操纵杆。蹬地后地板、门框和漩涡中未见站姿残影。绿白帽、圆耳及棕色双扣包在跳跃段保持可辨。闪光在门洞内柔和扩散，三根管芯同时达到各自亮峰，末帧仍为空门。
- 跳跃的手绘外沿约为原生 `x148–295, y146–288`，起跳姿势比计划的左边界向左约 20 px，后脚仍明显离地。入门约为跳跃线性尺寸的 63%，中心约为 (277, 184)。消隐主体含半透明外沿约为 41%，中心约为 (294, 188)。
- 无损 APNG 解码的 150 帧与导出前 RGB 完全一致。每帧时长字段为 `1/30` 秒，循环字段为 `0`。FFprobe 确认 MP4 为 H.264、yuv444p、534 × 485、30 fps、150 帧、5.000 秒，`moov` 位于 `mdat` 之前。
- Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播。196 张 APNG 截图逐像素匹配，捕获三轮完整的十段时间轴。MP4 自然尺寸为 534 × 485，播放到 5.000 秒触发结束事件。

| 文件 | 字节 | MiB |
|---|---:|---:|
| `preview.mp4` | 631,321 | 0.60 |
| `loop.png` | 11,119,493 | 10.60 |
| `key-moments.jpg` | 2,590,327 | 2.47 |
| `keyframes/`，12 张 | 3,817,142 | 3.64 |
| `source/`，13 张 | 37,670,708 | 35.93 |

## ImageGen 原件与提示词

| 本阶段原件 | 编辑输入（按顺序） | 生成文件 |
|---|---|---|
| `source/H_empty.png` | `018-H_pull_down` | `exec-429cfb73-d625-40a9-abd8-ddcab4b762e8.png` |
| `source/V_empty_1.png` | `H_empty + V_swirl_1` | `exec-be59feb8-2e15-4c30-bbe3-8bf71d57ebb7.png` |
| `source/V_empty_2.png` | `H_empty + V_swirl_2` | `exec-4c37d8f5-c56b-4d9e-9e8f-8c7deb7a3e47.png` |
| `source/V_empty_flash.png` | `H_empty` | `exec-049239a2-eb92-455b-800a-a2ce36439865.png` |
| `source/H_crouch.png` | `018-H_pull_down + H_empty` | `exec-23562506-075f-41e5-8412-89e24af82b9f.png` |
| `source/H_leap.png` | `H_empty + H_crouch` | `exec-857adce9-d56b-4cb0-bfa5-8c40a48cd119.png` |
| `source/H_enter.png` | `H_empty + H_leap` | `exec-3091c245-8869-400c-8ee2-59bb4495aab4.png` |
| `source/H_vanish.png` | `H_empty + H_enter` | `exec-f5470efe-0b6b-45c2-9cfb-bb5e666ab148.png` |

<details>
<summary>最终采用的八张原件提示词</summary>

### H_empty

```text
Use case: precise-object-edit. Image 1 is the edit target for an animation plate. Keep the exact whole-panel framing, watercolor grain and colored-pencil hatching. Completely remove the hamster, cap, leather backpack, feet and shadow. Reconstruct the exposed warm watercolor lab wall and paper diagrams, wooden floor, lower-left brass portal arch with its continuous riveted metal contour, and the uninterrupted blue swirling oval portal behind the hamster, continuing existing lines and colors precisely across the removed area. Preserve every already visible object and texture including the title DAY 14611 → DAY 21 / Go back., books, laboratory glass, flux capacitor, outer brass arch, floor objects, and DAY 21 console. CRITICAL: keep a single red ball lever diagonally lowered exactly where it is in Image 1, on top of the same dark shaft behind the console. Finish the small portion of knob and shaft formerly occluded by the paw, using the existing knob outline and position as the anchor (visible ball approximate native x309–313, y238–250). No additions. Return one full scene.
```

### V_empty_1

```text
Use case: precise-object-edit. Full animation plate, exact 382×372 equivalent framing of image 1. Lock the lever at image 1's exact lowered diagonal, console, labs, books, glass, title, wall, floor, outer brass arch and all surrounding colors and texture. Keep the hand-painted watercolor paper grain and colored-pencil hatching. Image 1 is the empty edit target; image 2 is a reference only for the direction and hand-painted curl strokes. Change only the streaks/arcs within the full unobstructed blue oval opening. Advance their apparent rotation clockwise by one third of a turn around the precise low-right curl center (80.3% width and 57.0% height). Keep that center stationary and keep the same blue/cyan palette, aperture boundary and amount of blue paper visible. Make the shift of the fine arms readable. Lift the pale blue glow slightly inside the 3 flux tube cores only. Keep the empty scene empty.
```

### V_empty_2

```text
Use case: precise-object-edit. Full animation plate, exact 382×372 equivalent framing of image 1. Lock the lever at image 1's exact lowered diagonal, console, labs, books, glass, title, wall, floor, outer brass arch and all surrounding colors and texture. Keep the hand-painted watercolor paper grain and colored-pencil hatching. Image 1 is the empty edit target; image 2 is a reference only for the direction and hand-painted curl strokes. Change only the streaks/arcs within the full unobstructed blue oval opening. Advance their apparent rotation clockwise by two thirds of a turn around the precise low-right curl center (80.3% width and 57.0% height). Keep that center stationary and keep the same blue/cyan palette, aperture boundary and amount of blue paper visible. Make the shift of the fine arms readable. Paint a clear pale-blue pulse within the 3 existing flux tube cores only. Keep the empty scene empty.
```

### V_empty_flash

```text
Use case: precise-object-edit. Image 1 is the exact empty panel and edit target. Make only TWO synchronized, localized painted light changes. First, a soft watercolor pale cyan and cream concentric swirl blooms inside the blue opening, centered on the existing low-right curl, at 80.3% of full width and 57% of full height. Keep the fine paper grain and colored-pencil streaks, with some original blue near the oval rim. Second, all THREE existing flux capacitor tubes at the left visibly pulse to their brightest instant together. Within each glass shell broaden the near-white pale cyan painted core, making it clearly brighter and thicker than in Image 1, especially the upright tube and both diagonal tubes. The inner bright area fills about three quarters of the width of each blue glass insert, with warm hand-painted white, cyan and chalk pencil texture. Keep tube housings, mounting bolt and wall exact. This is the reaction shot after entry, the room and entire arch empty with no hamster. Keep the single lowered red ball lever, its exact original position, the DAY 21 console, books, lab glass, wall and floor, framing and title exact. No neon graphics, no digital lens flare. Full original panel.
```

### H_crouch

```text
Use case: precise-object-edit. Full animation plate, exact 382×372 equivalent framing of image 1. Lock the lever at image 1's exact lowered diagonal, console, labs, books, glass, title, wall, floor, outer brass arch and all surrounding colors and texture. Keep the hand-painted watercolor paper grain and colored-pencil hatching. Image 1 is the pulled-down animation keyframe, the edit target. Image 2 is the matching empty plate reference for exposed wall and portal and the single fixed lever revealed on release. Paint the same young plump orange hamster doing a small anticipatory crouch, right paw tucked neatly in front of its own chest away from red ball. Its plump body dips 6–8 native pixels and leans eagerly forward into the opening. Hat and both ears dip together about 6 native pixels, head tilts slightly up to look intently into the vortex. Keep exactly the same green-and-cream trucker cap, orange round ears, orange pencil fur, brown leather double-strap backpack, same sizes and rear three-quarter angle. Tilt the backpack naturally with torso, keep the feet rooted, restore newly exposed background like image 2. The red lever stays fixed in Image 1's exact position. Return the full scene.
```

### H_leap

```text
Use case: precise-object-edit. Animation key painting. Image 1 is the full exact empty edit target. Image 2 is only the character-model reference for the identical young orange hamster, green-and-cream trucker cap, two round orange ears and brown double-buckle leather backpack in rear three-quarter view. Leave the full original image 1 camera and crop and every existing lab detail, including the single lowered red lever, invariant. Add one compact airborne hamster midway through a happy determined hop toward the blue portal. Exact placement in the whole panel: leftmost hind foot is at 44% of panel width, rightmost extended front paw is at 75% of panel width, highest hat/ear is at 36% of panel height, lowest hind foot is at 76% of panel height. Character is ONLY 31% of the whole panel width, centered horizontally at 60% of panel width and roughly 56% down. The belly and bottom of pack overlap the brass jamb and the edge of blue; the head and reaching paw are over the blue aperture; the feet are directly above the left foot of the brass frame, far to the right of the lab glass. Round, compact proportions, diagonally rising pose with tucked hind feet kicked back and one or both front paws reaching. Backpack tilts with the body, colored-pencil hatching and warm watercolor texture, soft pale cyan edge caught from the portal on forward side. The head is below the upper brass arc. Preserve a generous warm wall gap between the character and the flux capacitor. No hamster shadow or body on the floor, no motion lines. Return the exact full original panel with the new character placed inside those bounds.
```

### H_enter

```text
Use case: precise-object-edit. Draw on Image 1 (the empty panel and exact composition to preserve). Paint the same airborne hamster from Image 2 in the same leaping pose, now entirely inside the blue oval at a medium scale. Keep its green/cream cap, round ears, orange fur and brown double-strap backpack, and soften the contour with the painted blue light. The rendered hamster occupies a square roughly 25% of the full panel width, or 64% of the blue opening width at its widest. His silhouette is roughly between x=222 and x=317 and y=140 and y=234 on a 382×372 canvas. Rear toes are a little to the right of the left blue rim, and the forepaw stops an inch of blue before the right rim, leaving a clear band of the existing blue vortex visible on both sides. Center the hamster just above and a bit left of the vortex curl. Keep the exact full image 1 crop, title, brass rim, single lowered red handle, console, book stack, wall and floor. Warm watercolor paper and colored-pencil texture.
```

### H_vanish

```text
Use case: precise-object-edit. Use Image 1 as the exact empty edit target and Image 2 as the character and rear three-quarter airborne pose reference. Add only the same small fading orange hamster to the inner third of the blue vortex. Paint it about 56 by 56 pixels relative to a 382×372 scene, about 2.4 times the diameter of the red lever knob below. The whole little hamster sits directly above the existing curl in the right half of the portal, centered nearly above the red handle but a little left of it. Place the cap at about 44% of the full panel height, the pink rear toes at 58% height, and the feet at about 70% of the full panel width. The hamster's green and cream cap, orange ears, dark eye, boots-free pink paws and brown double-strap backpack are all still lightly visible under pale blue watercolor and curved hand-painted cyan-white portal strokes. Give it the same reaching forward paw and two kicked-back toes, dissolving gently into the curl. Leave the surrounding blue, original camera, exact one lowered lever, brass rim, books, glass, title and DAY 21 console untouched. Return the full same panel.
```

</details>
