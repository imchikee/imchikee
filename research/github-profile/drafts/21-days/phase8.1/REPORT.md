# Phase 8.1 · Act 8「Go back.」

## 原画与取景

以九格原图 `hamster-storyboard-v1.png`（1254 × 1254）的 `[435, 827, 382, 372]` 为 P0。年轻仓鼠侧背朝向蓝色漩涡，前爪已抬向红杆，黄铜外拱固定在后方，右下的 `DAY 21` 控制台挡住操纵杆支点。左侧是书堆、试管和三管通量电容器，标题与墙上字样均取自原画。

沿用 `story.js` 的 5.000 秒和 `xMidYMin slice`。画面按宽度放大为 534 × 485，顶部对齐，底部裁去约 25.05 个原生像素。红球、前爪、抬头、漩涡和三根管均在输出内。蓄势通过侧脸、前爪和背包的重心变化来读，脚部主要在原生帧可见。

## 动作节奏

| 帧（含首尾） | 起始时间 | 角色与红杆 | 漩涡与发光管 |
|---|---:|---|---|
| 000–013 | 0.000 s | P0，抬爪等待 | P0 |
| 014–017 | 0.467 s | `H_pull_mid`，伸爪带动红球 | 以 6 帧步长起转 |
| 018–047 | 0.600 s | `H_pull_down`，红球落向控制台右侧 | 022 起每 4 帧换相 |
| 048–053 | 1.600 s | `H_step_mid`，前爪收回，侧脸转向门内 | 每 4 帧换相 |
| 054–109 | 1.800 s | `H_step_ready`，略抬视线，身体与背包向门内带出重心 | 每 4 帧换相 |
| 110–115 | 3.667 s | 回到松手过渡 | `V_swirl_2` |
| 116–121 | 3.867 s | 回到拉杆到位 | P0 |
| 122–126 | 4.067 s | 回到半拉 | `V_swirl_1` |
| 127–149 | 4.233 s | P0，稳定归位 | P0 |

漩涡通道按 P0、`V_swirl_1`、`V_swirl_2` 轮换，保留蓝色纸纹和浅色笔触。蓝管亮度跟随同一手绘相态。022 帧开始采用四帧步长，保留此前已出现的 `V_swirl_1` 至 025 帧。110 帧恢复六帧步长。

## ImageGen 原件

内置 ImageGen，使用 `precise-object-edit`。首轮编辑源为 382 × 372 原生裁区经 Lanczos 放大四倍的 1528 × 1488 参考图。两张松手姿势经局部重绘把红球保持在拉下位置，漩涡相态经重绘收近漩涡中心。下表是最终使用的图像原件，`source/` 中为原样副本。

| 仓库文件 | ImageGen 原文件 |
|---|---|
| `source/H_pull_mid.png` | `exec-480275ef-e6ab-45cd-b15e-2d0bf86b4dc5.png` |
| `source/H_pull_down.png` | `exec-37df941b-6e91-4e1e-8829-cfe9454b6f5a.png` |
| `source/H_step_mid.png` | `exec-055c6e58-9df1-4be8-b251-ef3d8d69be15.png` |
| `source/H_step_ready.png` | `exec-a1a46610-6b27-4938-8c3f-96ef863f4193.png` |
| `source/V_swirl_1.png` | `exec-5136a854-08a3-4034-aefb-02f77296b03b.png` |
| `source/V_swirl_2.png` | `exec-d761e7cf-c38e-41cb-bab1-df333e0ccc33.png` |

<details>
<summary>实际使用的提示词和参考图</summary>

`H_pull_mid`、`H_pull_down`、`V_swirl_1`、`V_swirl_2` 使用四倍 P0。 `H_step_mid` 先用 `H_pull_down` 原件作编辑目标，并参考首轮收爪姿势 `exec-1ecde1fa-a015-4bda-8884-b97d1e627ce4.png`。 `H_step_ready` 以最终采用的 `H_step_mid` 原件为编辑目标。

### H_pull_mid

```text
Use case: precise-object-edit. Image 1 is the edit target, the exact full hand-painted storyboard panel. Return one full panel in the same nearly square aspect ratio, same composition, framing and bounds, no new border. Keep the lettering, walls, stacked books, lab glass, floor, yellow brass arch and its rivets and pipes, and the rigid DAY 21 console and its screen, gauge and buttons in the same positions. Preserve the imperfect warm colored-pencil hatching and watercolor grain, original palette and lighting, no digital glow or gradients. Change only the hamster and its red ball lever. Keep this exact young orange hamster seen mostly from behind, its small side profile, both round orange ears, green and cream trucker hat with green bill and visible green back strap, and same brown leather double-strap backpack with original buckles. Preserve their exact size, pencil texture, shape and shading. Keep the hamster planted at the same scale and same rear three-quarter camera angle, with the pose difference small and localized. Redraw one whole connected forearm and paw. There must be only ONE red ball lever, on the original pivot directly behind the upper-left edge of the console. Keep the console plate itself intact. Preserve the existing painted portal pattern and fill any opening where the old silhouette and old red ball were. Paint the halfway lever pull. Move the red knob from (295,234) to about (301,241) in native 382 by 372 coordinates, drawing the single dark shaft smoothly between the red ball and its original pivot behind the console. The same viewer-right paw follows the shaft down and right, the head and torso dip toward the portal just 2–3 native pixels. Ears, green hat and bag follow together subtly.
```

### H_pull_down

```text
Use case: precise-object-edit. Image 1 is the edit target, the exact full hand-painted storyboard panel. Return one full panel in the same nearly square aspect ratio, same composition, framing and bounds, no new border. Keep the lettering, walls, stacked books, lab glass, floor, yellow brass arch and its rivets and pipes, and the rigid DAY 21 console and its screen, gauge and buttons in the same positions. Preserve the imperfect warm colored-pencil hatching and watercolor grain, original palette and lighting, no digital glow or gradients. Change only the hamster and its red ball lever. Keep this exact young orange hamster seen mostly from behind, its small side profile, both round orange ears, green and cream trucker hat with green bill and visible green back strap, and same brown leather double-strap backpack with original buckles. Preserve their exact size, pencil texture, shape and shading. Keep the hamster planted at the same scale and same rear three-quarter camera angle, with the pose difference small and localized. Redraw one whole connected forearm and paw. There must be only ONE red ball lever, on the original pivot directly behind the upper-left edge of the console. Keep the console plate itself intact. Preserve the existing painted portal pattern and fill any opening where the old silhouette and old red ball were. Paint the lever fully pulled. Move the red knob from (295,234) to about (309,250) in native 382 by 372 coordinates. The single shaft should lean diagonally from its original pivot up-right with the orange hamster's raised right paw holding it, slightly farther forward and lower than in P0. Draw the body slightly bent forward in the direction of the gate, cap and ears only a few native pixels lower, backpack subtly following.
```

### H_step_mid

```text
Use case: precise-object-edit. Image 1 is the edit target, the exact full colored-pencil and watercolor Act 8 illustration with the lever pulled diagonally down and right by the hamster. Image 2 is a pose reference only for the retracted paw and slightly turned away face. Maintain exact framing of image 1 and preserve all static elements. Paint a tiny animation keyframe change to image 1. Move only the extended forearm and paw back toward the hamster's own chest to clearly release the lever, with paw resting in front of chest like image 2. Where the paw moves away, paint back the matching textured blue portal and reveal the same dark lever shaft from the same original behind-console pivot. CRITICAL: the red ball remains in the exact same lowered rightward pixel position as image 1; keep its exact painted outline, red shading and scale, and preserve one single lever only. Draw the orange hamster looking a little more fully away toward the gate, subtly hide part of eye. Keep the head size, round ears, warm orange pencil fur, green and cream trucker hat and leather double strap backpack intact with the same pose and dimensions, feet planted. No added motion lines, no glow changes.
```

### H_step_ready

```text
Use case: precise-object-edit. Edit only the exact full panel in image 1. Keep exact crop, camera, dimensions, background, pencil and watercolor grain. This is the next keyframe after the hamster has released the red lever, which stays in exactly the same rightward position and same size with one red ball. Make a barely perceptible whole-body animation adjustment: the hamster subtly lifts the muzzle from its almost hidden three-quarter profile so we can see a thin sliver of the dark eye as it looks into the gate, its retracted paw raises a touch close to its chest, and the character shifts weight forward toward screen-right, giving a tiny forward tilt to the same brown leather backpack. Raise the muzzle no more than 5 pixels at the native 382 x 372 scale. Critically the cap crown must stay the same height and occupy the same slot below the arch, and both round ears stay at their current vertical positions. Do not raise the whole body, cap, ears or backpack. Eyes, ears, fur and green/cream hat must show the same individual in the same view at the same scale. The still image should look very close to the reference with only that slight lift of gaze and forward lean. Keep ALL static image structure and blue colored pencil portal strokes in place.
```

### V_swirl_1

```text
Use case: precise-object-edit. Image 1 is the exact stationary Act 8 colored-pencil illustration and edit target. Edit only the streaks and arcs within the existing blue portal and the bright inner cores of the three existing flux capacitor tubes. Exact same full panel, crop, size and all original texture. Keep the hamster, its red lever, the existing console and the brass frame fixed. Below the middle of the oval portal, near its right side, find the original little pale curl, just above and slightly to the right of the red lever ball. THIS exact curl endpoint (80.3% of the whole panel width from left and 57.0% of the whole panel height from top) is the center around which all original spiral strokes visually progress clockwise by one-third of a turn. Leave the center at that exact low/right location; do not move it to the geometric center of the oval. Keep the oval contour, cyan border, the same faint powder blue and paper-white contrast, granular colored-pencil hatching and hand-painted pencil grain. Imagine the same original arms winding toward the same original curl center, shifted along the same curve only. Tiny pale-blue lift within each of the three already bright tube cores only; keep naturally painted texture and surrounding warm wall as is.
```

### V_swirl_2

```text
Use case: precise-object-edit. Image 1 is the exact stationary Act 8 colored-pencil illustration and edit target. Edit only the streaks and arcs within the existing blue portal and the bright inner cores of the three existing flux capacitor tubes. Exact same full panel, crop, size and all original texture. Keep the hamster, its red lever, the existing console and the brass frame fixed. Below the middle of the oval portal, near its right side, find the original little pale curl, just above and slightly to the right of the red lever ball. THIS exact curl endpoint (80.3% of the whole panel width from left and 57.0% of the whole panel height from top) is the center around which all original spiral strokes visually progress clockwise by two-thirds of a turn. Leave the center at that exact low/right location; do not move it to the geometric center of the oval. Keep the oval contour, cyan border, the same faint powder blue and paper-white contrast, granular colored-pencil hatching and hand-painted pencil grain. Imagine the same original arms winding toward the same original curl center, shifted along the same curve only. Tiny pale-blue lift within each of the three already bright tube cores only; keep naturally painted texture and surrounding warm wall as is.
```

</details>

## 配准与遮挡

脚本从原图裁出 RGB 底板，按标题字边、门的固定金属结构、左侧书脊和控制台面板搜索整张原件的统一缩放（±3%）和平移（±8 原生像素），以截断边缘误差确定位置。配准后用 Lanczos 采样回 382 × 372。

漩涡层只取蓝色开口内部和三根蓝管内芯，并避开 P0 的前爪、头像和原红杆遮挡；角色层在其上方，取原动作与新动作扫过的轮廓，包含旧红球让出的局部背景。控制台、书堆与试管、原画在帽耳上方已经露出的门框通过固定轮廓保护。空间羽化限在遮罩内部。显示重采样后再次填回底板的固定区，阻止插值扩散改变静态像素。每一帧只使用该时刻的姿势和相态。

运行 `python3 build.py` 复现全部关键帧和三个预览文件。需要 Pillow 和 FFmpeg。

## 自检

- 六张采用原件的最佳缩放与平移均为 `(0%, 0, 0)`。逐张对照原生与 534 × 485 关键画面，绿白帽、圆耳、橘毛与棕色双扣包维持同一个侧背视角。拉杆阶段红球向右下移，松手后保持启动位。旧杆和红球位置由手绘底纹补回，逐张检查可见单根操纵杆。帽和包有手绘轮廓差异，蓄势以收爪和略抬视线为主，脚步在显示裁区里较弱。
- 三张手绘相态使蓝色笔纹循环流转，带有少量中心和线条变化。开口边缘、黄铜外拱与管壳保持稳定，灯芯的变化较轻微。相态的转角按画面观感判断。
- 原生与显示帧逐一校验非活动遮罩区及硬保护区，与 P0 均为 0 像素差。原生第 000、149 帧与裁出的 P0 完全相同，显示首尾帧与同一显示取景的 P0 完全相同。
- APNG 解码的全部 150 帧与导出前 RGB 一致。帧控块逐一校验为 1/30 秒，循环次数字段为 0，总长 5.000 秒。FFprobe 确认 MP4 为 534 × 485、30 fps、150 帧、5.000 秒。
- 在本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 连续实播 11.139 秒。169 张取样截图均逐像素匹配 APNG 帧，两轮均捕获拉杆、收爪、前倾蓄势、漩涡换相和归位。逐张查看两轮取样，拉杆与松手清楚可辨，前倾幅度较小，循环接缝回到原画。
