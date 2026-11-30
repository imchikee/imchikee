# Phase 9.4 · 第九幕「Take your own place.」

以 Phase 9.3（`6d9e113`）为基线。在碰触前、滑落中、起跳和落座各加一张彩铅过渡帧。滑落、腾空和接书的停留分别由 16、18、16 帧缩短到 8、6、9 帧。

| 帧（含首尾） | 帧数 | 姿势 |
| --- | ---: | --- |
| 000–017 | 18 | `A_sneak` |
| 018–022 | 5 | `B_poke_reach` |
| 023–040 | 18 | `P0` |
| 041–053 | 13 | `A_ko_dizzy` |
| 054–059 | 6 | `B_ko_sliding` |
| 060–067 | 8 | `A_ko_fall_out` |
| 068–072 | 5 | `B_hop_launch` |
| 073–078 | 6 | `A_step_takeover` |
| 079–083 | 5 | `B_hop_land` |
| 084–092 | 9 | `A_settle_grab` |
| 093–128 | 36 | `E_seated_proud` |
| 129–136 | 8 | `E_seated_blink` |
| 137–203 | 67 | `E_seated_proud` |

## 原件与合成

Phase 9.3 的九张源图逐字节保留，八个既有姿势在原生和显示尺寸均逐像素一致。`CROSSING` 使用 `6d9e113` 的原始坐标。四张过渡源图保存在 `source/`，均由内置 ImageGen 的 `precise-object-edit` 工作流绘制。每次编辑输入两张原生关键帧，各自经 Lanczos 放大到 1544 × 1488。起跳和落座两张替换源图为 ImageGen 输出的逐字节副本。

| 过渡源图 | 参考帧（主编辑目标、动作参考） | 源图 SHA-256 |
| --- | --- | --- |
| `B_poke_reach.png` | Phase 9.3 的 000、022 | `a3b24ca0f15091eb33456b88b7e4e189a7a9ddf59bf72b4d81455c19fc20c92e` |
| `B_ko_sliding.png` | Phase 9.3 的 046、064 | `cf5ae1b9d9561981d1d556e275655b63967f19a238288938588934a58856c9bb` |
| `B_hop_launch.png` | Phase 9.4 的 `073-A_step_takeover`、`060-A_ko_fall_out` | `c6642d42ea2881edb11aec97afcadb18199dcd53369aa7cf2ae197c97e817bee` |
| `B_hop_land.png` | Phase 9.4 的 `084-A_settle_grab`、`073-A_step_takeover` | `9445b303d8731bea5131283b3d5e96d14199cae55075cb7997b119fb8473cc6f` |

通过 Pillow `Image.composite` 和空间蒙版合成，复用 `UNHELD_BOOK` 恢复书页和封面。滑落帧的前景画层上移 7 个原生像素配准，使两只叉眼露在固定书页上方。起跳画层在角色蒙版内左移 9、下移 5 个原生像素，以画中鼻尖为参照，落在比 073 约右 20、下 12 像素的位置。落座在书角的两个小范围内保留前爪与书页的接触。起跳和落座的合成蒙版以外使用 `E_duck_gone` 底图。

## 验证

- 以 386 × 372 原生尺寸并排检查 060 → 068 → 073 和 079 → 084 → 093。068 的两只粉色后脚完整可见，脸颊、纽扣眼间距、帽型和紧凑轮廓与 073 连贯。079 的脸颊约 180 像素宽，帽顶比 084 高约 10 像素，短前爪接触书的外上角，后脚藏于椅背和桌后。由于 084 的着力点在书的两侧，触及上角需要将前爪抬高约 40–45 像素。
- 灯和笔筒、书堆、桌面和固定边界在 386 × 372、534 × 485 下均为 0 像素差异。起跳、腾空和落座逐帧查看墙面，两种尺寸均验证蒙版外的墙面与 `E_duck_gone` 像素一致。
- `loop.png` 为 534 × 485，204 帧、每帧精确 1/30 秒、`loop=0`。逐帧解码 RGB 与渲染逐字节一致。片内依时间正向播放，最后一帧保持独坐；仅在下一轮开始时回到读书准备。
- `preview.mp4` 由 `libx264 -crf 16 -pix_fmt yuv444p -movflags +faststart` 编码。FFprobe 验证 H.264、yuv444p、534 × 485、30 fps、204 帧、6.800 秒，且 `moov` 位于 `mdat` 之前。
- Chrome 158.0.8127.36 以 534 × 485、DPR 1 本地实播 14.5 秒。214 张截图的 RGB 与对应帧完全一致，覆盖 12 个姿势和两轮完整正向播放。
- 和替换前的 Phase 9.4（`cebf6e8`）逐帧对比，204 帧中只有 068–072、079–083 的 RGB 变化，其余源图和关键帧文件逐字节一致。
- 运行 `python build.py` 可重建 12 张原生姿势、单独的第 203 帧、4 × 3 关键帧图、APNG 和 MP4。

## ImageGen 提示词

### `B_poke_reach`

```text
Use case: precise-object-edit. Asset type: Act 9 hand-painted animation in-between. Image 1: 000-A_sneak (preceding pose); Image 2: 022-P0 (following pose). Use Image 1 as edit target and Image 2 only as the endpoint for its silver prop and paw. Make the rear hamster lean 6–8 native px forward-left, extending the same silver prop and its pink paw into the visible gap, with the tip about 4–6 native px from the reader’s back, strictly halfway to contact. Keep the foreground reader, dark button eyes, tiny peaceful smile and paws on the book as in Image 1; ears perk by only 1–2 native px. No yellow impact star, no surprise marks. Match Image 1 background exactly. Preserve full panel crop, title, all static props and lamp, beige wall and right shelf, exact position and exact white “C++” lettering on the book, warm colored-pencil grain and same green cream caps and tiny shiny dark button eyes with no white sclera. Create ONE complete crisp hand-painted frame. No interpolation or image blending. Native coordinates refer to the 386×372 grid. Retain the near-square landscape framing.
```

### `B_ko_sliding`

```text
Use case: precise-object-edit. Use Image 1 as the actual editing canvas, keep its exact perspective and full panel; Image 2 is only the later endpoint. Draw the first reader partially slid off the seat behind the left side of the fixed book, still showing two fully intact clearly legible dark brown X eyes ABOVE the top edge of the left book pages. Tilt the head the other way if needed so NEITHER X is covered. The cap top is around half the canvas height (native y186), cap and pink ears and two orbiting yellow dizzy stars move only 20 native pixels down and 5 left from Image 1. Tuck lower muzzle and both forepaws behind fixed book/chair. Keep the exact original blue C++ book registered to Image 1, with the right half of the blue-grey chair appearing empty. Rear hamster stays tall and leans toward the left by only a half-ear width, raising two empty pink paws in front. Do not move the rear hamster into the final position of Image 2, just start his lean. Preserve exact title, fixed lamp, desk, book pile, original proportions and warm colored-pencil grain. No added objects. One crisp full panel.
```

### `B_hop_launch`

内置 ImageGen 原件 `exec-6657f58b-6a73-4a9c-8c3d-572f9f4013e3.png`。

```text
Use case: precise-object-edit. Image 1 (frame 073) is the editing canvas. Image 2 (frame 060) is a previous beat for continuity only; do not borrow its position or framing. This is a NEAR DUPLICATE of Image 1 for consecutive animation frames. The only substantial change is to translate the SAME WHOLE HAMSTER right 20 native pixels and down 12 native pixels. The viewer must immediately see that the motion is tiny. Use absolute normalized canvas landmarks, which apply at any output size: Image 1 nose is at (36.7% width, 53.7% height); NEW nose must be at (42% width, 57% height); the green top button must be centered near (53.5% width, 35% height); the leading pink front paw extends left to x≈25% and the rump ends around x≈76%; outermost pink hind foot reaches x≈81% (near the beginning of the far-right stack). Leave a little breathing room above and left of the blue right stack so BOTH pink hind feet remain clearly separated and entirely visible. Angle the compact original body a little more steeply upwards-left, reaching with the two pink front paws just above the empty chair's right rim. Keep two subtle pencil motion arcs behind the back. Exactly one hamster, two forepaws, two pink hind feet, one tiny round cream tail. Match Image 1's exact wide chubby cheek silhouette, small dark shiny button eyes and spacing, furrowed eyebrows, small curved confident smile, round pink ears, green and cream trucker cap with its viewer-left brim, and compact round proportions. Avoid any head narrowing or torso stretching. Freeze exact framing, wall, bookshelf, desk, lamp, pencil cup, right book stack, empty chair, and open blue book with crisp exact text “C++”. Restore the exposed wall and chair behind the moved hamster. Same warm colored pencil grain. Return one full near-square landscape panel, no borders.
```

### `B_hop_land`

内置 ImageGen 原件 `exec-a79e2dfa-0a60-46b2-9b8c-2a5ae6f84fdb.png`。

```text
Use case: precise-object-edit. IMAGE 1 (084) is the editing canvas and precise on-model hamster portrait; IMAGE 2 (073) is solely the preceding airborne beat for context. Move ONLY the hamster in Image 1 straight up by a small, visible 9 native pixels, with nose, cheeks, both eyes, ears and cap translating together and keeping the exact same widths and shapes. IMPORTANT placement in the finished image regardless of output size: center of the green cap button at x=47.5% of panel width, y=36% of panel height (cap top at y≈35.6%, about 132 on a 372 pixel tall panel); tip of nose centered at x=34%, y=58.5%; both eyes about 2.5% of the panel height above the original, NOT at the original height; cheek silhouette still fills x≈15% to 63%, with the exact same ultra-wide mochi/dumpling shape. Keep the same wide low green and cream cap and viewer-left brim, round ears, pure dark eyes with their existing round highlights and no white sclera, whiskers, nose, smile and warm pencil fur. Repaint both short stubby front paws as compact pink paws just touching the upper outer corners of the open book, viewer-left near (15%,70%) and viewer-right near (55%,71%), fingers only slightly over the blue hardcover corners. Keep the body low and broad, paws attached, hind feet hidden by chair and desk. Exact background, framing, title, lamp, cup, chair, bookshelf, stack and exact book location and lettering “C++” as in Image 1. One full panel, one hamster, no trails. Do not shrink or redraw the character's face, eyes or cheeks. The clearly perceptible vertical lift of the face and cap above Image 1 is mandatory.
```
