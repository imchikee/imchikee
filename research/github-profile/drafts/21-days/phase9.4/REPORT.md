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

Phase 9.3 的九张源图逐字节保留，八个既有姿势在原生和显示尺寸均逐像素一致。`CROSSING` 使用 `6d9e113` 的原始坐标。四张新源图保存在 `source/`，均由内置 ImageGen 的 `precise-object-edit` 工作流绘制。每张输入为相邻两张原生关键帧，各自经 Lanczos 放大到 1544 × 1488。

| 新源图 | Phase 9.3 参考帧 | 源图 SHA-256 |
| --- | --- | --- |
| `B_poke_reach.png` | 000、022 | `a3b24ca0f15091eb33456b88b7e4e189a7a9ddf59bf72b4d81455c19fc20c92e` |
| `B_ko_sliding.png` | 046、064 | `cf5ae1b9d9561981d1d556e275655b63967f19a238288938588934a58856c9bb` |
| `B_hop_launch.png` | 064、080 | `9f6c5db7da0fc613c59e4a2bb5faa1dcc2a6c6ac8018c6ccd3baad46607a34d3` |
| `B_hop_land.png` | 080、098 | `afab7586512828ce15e2916a6162b27ca2625d096e6e9235653a82f967c39fc5` |

通过 Pillow `Image.composite` 和空间蒙版合成，复用 `UNHELD_BOOK` 恢复书页和封面。滑落帧的前景画层上移 7 个原生像素配准，使两只叉眼露在固定书页上方。起跳和落座蒙版包住角色、椅子和书。蒙版以外使用 `E_duck_gone` 底图。

## 验证

- 导出前以 386 × 372 原生尺寸并排查看新帧及各自的两张相邻帧。伸爪保留原读书黑眼和微笑，银色道具在接触前留出间隙。滑落帧保留两只叉眼及两颗星，露出右侧椅背。起跳帧只有一只仓鼠，原读者已退出，后脚蹬离右侧。落座帧双爪贴住书角，后脚藏于椅子和桌后。落座帽峰约在原生 y132，位于相邻原画之间，比提示词目标 y124 低约 8 像素。
- 灯和笔筒、书堆、桌面和固定边界在 386 × 372、534 × 485 下均为 0 像素差异。起跳、腾空和落座逐帧查看墙面，两种尺寸均验证蒙版外的墙面与 `E_duck_gone` 像素一致。
- `loop.png` 为 534 × 485，204 帧、每帧精确 1/30 秒、`loop=0`。逐帧解码 RGB 与渲染逐字节一致。片内依时间正向播放，最后一帧保持独坐；仅在下一轮开始时回到读书准备。
- `preview.mp4` 由 `libx264 -crf 16 -pix_fmt yuv444p -movflags +faststart` 编码。FFprobe 验证 H.264、yuv444p、534 × 485、30 fps、204 帧、6.800 秒，且 `moov` 位于 `mdat` 之前。
- Chrome 158.0.8127.36 以 534 × 485、DPR 1 本地实播 14.5 秒。213 张截图的 RGB 与对应帧完全一致，覆盖 12 个姿势和两轮完整正向播放。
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

```text
Use case: precise-object-edit. Keep Image 1 as the actual editing canvas, its composition remains fixed. Image 2 is only a character anatomy reference. In Image 1, completely erase tiny yellow stars and green/pink remnants of the old reader, restoring the wall behind the left edge of the C++ book. Keep the empty blue-grey chair, entire book and all room props at their exact Image 1 locations. Edit only the hamster on the right: shift its green hat, ears, serious face, and left-reaching paws LEFT BY ABOUT ONE EAR WIDTH, about 25px of a 386px image, staying clearly to the RIGHT of the center of the frame. Its hat remains about the SAME HEIGHT as the hat in Image 1. Paint the rest of its full plump body visible within the beige wall gap right of the empty chair. Add a rounded low rump, a tiny cream tail and a distinct rear pink foot pushing off to the right, higher than the original desk and inside the right stack of books. Both front paws stay extended toward the empty chair. The pose is diagonal and coiled low, like the first instant of launching, with head higher and rump lower. No new surface under the rear foot. Do not use the position of Image 2, it is the later jump peak for anatomy only. One complete warm colored-pencil still, framing unchanged.
```

### `B_hop_land`

```text
Use case: precise-object-edit. One warm hand-painted color pencil animation frame. Edit Image 2, using Image 1 only as the preceding airborne reference. Land into the original navy chair: exactly one plump hamster, head centered over C++ at native x162, cap peak at native y124 (normalized canvas height 33.3%, just above Image 2 cap by roughly 16–20 native pixels). Keep front pink paws touching extreme upper outer book corners around x54 and x211, y260, as it settles, happy cheeky small closed smile, round dark shiny eyes each with a single pinprick white catchlight and no sclera, feet hidden by chair and desk. Soft belly seated behind book. Preserve the exact C++ book and original position, and keep the wall/shelf exactly like Image 2. No motion marks on the wall. Preserve exact title, fixed lamp, desk, book pile, framing and original green/cream cap. Same complete close-to-square panel.
```
