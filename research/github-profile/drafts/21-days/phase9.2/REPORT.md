# Phase 9.2 · 第九幕「Take your own place.」

平静读书 → 原画碰触 → 眩晕滑落、空椅露出 → 从右向左跨入并接书 → 独坐眨眼。第 203 帧停在独坐微笑，下一轮从第 000 帧重新开始。

## 帧表

| 帧（含首尾） | 姿势 | 画面 |
| --- | --- | --- |
| 000–021 | `A_sneak` | 前景低头读书，后方举起道具，留出接触前的间隙 |
| 022–045 | `P0` | 原画的黄色碰触星和前景惊讶表情 |
| 046–063 | `A_ko_dizzy` | 前景双眼变成叉形，带两颗星向左下歪倒，双爪松书 |
| 064–079 | `A_ko_fall_out` | 书左只剩帽沿、耳朵和星，后方角色伸爪迈向空椅 |
| 080–097 | `A_step_takeover` | 单只仓鼠悬身向左接位，双爪伸向书页 |
| 098–113 | `A_settle_grab` | 坐下扶住书，目光略向下 |
| 114–145 | `E_seated_proud` | 独坐微笑 |
| 146–154 | `E_seated_blink` | 笑眼 |
| 155–203 | `E_seated_proud` | 睁眼微笑，保持至片尾 |

## 素材与提示词

P0 从 `cpp-humor/storyboards/21-days/hamster-storyboard-v1.png` 的 `(846, 827, 1232, 1199)` 裁出，RGB 原样保存为 `source/P0.png`，独立构建时直接读取。P0 和第 9.1 版的 `066-E_seated_proud.png` 都先以 Lanczos 放大到 1544 × 1488，作为下表参考。`E_duck_gone.png`、`E_seated_proud.png`、`E_seated_blink.png` 从第 9.1 版逐字节复制。接位试稿为内置 ImageGen 输出 `exec-4e50a9ae-34f5-46b2-975f-aadb9b735d63.png`，仅作生成参考。

五张新原件均来自内置 ImageGen，提示词使用 `precise-object-edit`，`source/` 中的文件与各自原件逐字节一致。

| 新姿势 | 参考图顺序 | 内置 ImageGen 输出文件标识 | SHA-256 |
| --- | --- | --- | --- |
| `A_sneak` | P0 | `exec-ed0ed94a-dc7c-476d-a16e-fdddc3c1db03` | `262a1639d428b49bf760fbd0d5b08e75c5893c8cbb0363b445e13abe2882f66d` |
| `A_ko_dizzy` | P0 → 落座参考 | `exec-40ff4925-b74b-4c6e-bc2c-03d7b870d7ce` | `b557eb1a8d7feea0fcf0f3ed11ebae7bd9bd7bd6e0b3262783b116f3499a6ee3` |
| `A_ko_fall_out` | P0 → 落座参考 → 接位试稿 | `exec-736d7a5d-708b-49a7-992d-71d5a07b6aaa` | `ab79c2a8570e5d80e20ebdfafd6a9b89f6f56b1d4e595168740ffd7da9b420ce` |
| `A_step_takeover` | 落座参考 → P0 → 接位试稿 | `exec-e98f717f-8b9c-4f82-8b26-a3c945cf9566` | `c52d52e0b2b49732dfe37e4edab9d59d07cc43a86f5754b8527eec475e5a241b` |
| `A_settle_grab` | 落座参考 | `exec-e83e7a49-083e-47fd-b597-8a30cfa4c80a` | `ba28bb4ecefb4cfa5bf5895208076bd270d64e4c0fa1353dcf4851066ec00421` |

### `A_sneak`

```text
Use case: precise-object-edit. Image 1 is the edit target. Paint the moment BEFORE contact. Change the front hamster’s shocked expression to calm reading: eyes visibly looking down into the book, relaxed brows, tiny closed neutral mouth. Erase all three orange surprise marks on the left and erase the yellow burst between the hamsters, restoring the underlying scene. Preserve the rear hamster’s determined face. Pull its raised paw and the same tiny silver cartoon prop about 15–20 native pixels rightward as it leans slightly back, leaving a clear visible gap between the prop and the reader’s back. No contact. Keep the identical full-frame crop, original lettering “DAY 21” and “Take your own place.”, exact pencil grain, warm orange fur, pink ears, green-and-cream cap with brim pointing viewer-left, beige wall, lamp, pencil cup, wooden desk and right book pile. Keep the open navy book anchored at native x52–218/y252–334, with clear original white “C++”. Coordinates are on a 386×372 grid (multiply by four in the supplied reference). Whole illustrated panel, no borders added.
```

### `A_ko_dizzy`

```text
Use case: precise-object-edit. Image 1 is the edit target. Image 2 is a reference for the desk and chair, not a second scene. Paint a wholesome picture-book dizzy faint immediately after the original gag. Front hamster slumps diagonally down-left about 15–20 native pixels with cap tilted 20–25 degrees counterclockwise. Draw two dark brown X eyes, a tiny wobbly faint mouth, and 2–3 unmistakable small yellow pencil stars floating over its tilted cap. Both pink paws have slipped off the book edges, with visible separation from the book. The book is independently supported by the desk. The rear hamster stays on the right, serious, with visibly empty lowered paws. Erase the silver prop, starburst at the back and all orange surprise marks. No blood, injury or wound. Keep the identical full-frame crop, original lettering “DAY 21” and “Take your own place.”, exact pencil grain, warm orange fur, pink ears, green-and-cream cap with brim pointing viewer-left, beige wall, lamp, pencil cup, wooden desk and right book pile. Keep the open navy book anchored at native x52–218/y252–334, with clear original white “C++”. Coordinates are on a 386×372 grid (multiply by four in the supplied reference). Whole illustrated panel, no borders added.
```

### `A_ko_fall_out`

```text
Use case: precise-object-edit. Image 1 is the original and the edit target. Image 2 provides the exact restored shelf, beige wall, desk and pencil grain. Image 3 is continuity reference for the empty unheld C++ book and the SAME dark blue-grey chair, which must remain centered directly behind the C++ book, with edges x112–255 and back crest around y228 on the native 386×372 canvas. Render the beat just BEFORE Image 3. Precisely copy Image 3’s book position, shape, page geometry and text without covering either edge with a paw. At the far-left edge of the book, the departing first hamster should be nearly gone. Show ONLY the top of a tilted green cream cap rim, one pink ear and two tiny yellow dizzy stars peeking above the book around x58–100, y232–260. No face, paws or body for the departing hamster. The chair is unambiguously empty. Behind the desk, the sole visible Future hamster with determined brows leans left from x255, first step toward the empty chair with two open pink paws reaching left; bottom of its body obscured by the desk foreground, no visible foot resting on top of the desk. Silver prop is already out of sight. Restore the uncovered shelf at far right. Keep picture book colored-pencil style, light and warm orange fur, left-facing cap brim, original title, framing, lamp, pencil cup and right book stack exactly.
```

### `A_step_takeover`

```text
Use case: precise-object-edit. Image 1 is the target seated full panel and controls props, lettering and background; Image 2 shows the Future hamster character; Image 3 shows the exact desired mid-step geometry except the cap starts too high. Match Image 3's clearly right-shifted single orange hamster and show it hopping left with both open front paws hovering above the blue book, still separated from it. Redraw that hamster in a slightly lower, compact crouch with cap top at exactly 31–32% of canvas height; torso center x55% and slightly right of its cap. Proud subtle smirk and determined eyebrows, left-pointing green cap and two pink ears, warm orange pencil hatch. Shorten reach slightly as needed to keep both pink paws above page curve. Keep light curved pencil motion marks on right. Match Image 3's blue C++ book exactly, free of any paws and at desk level, and the dark blue-grey chair at x135–255 behind the book. Whole right bookshelf and wall restored as in Image 1. Exactly one hamster. Keep Image 1's verbatim title, dimensions, crop, desk, cup, lamp, books and their placement.
```

### `A_settle_grab`

```text
Use case: precise-object-edit. Image 1 is the only target. Paint a nearly pixel-locked single animation frame of the same final seated hamster, with its two hands, book and chair copied verbatim. Keep identical eye shape and size. Use absolute canvas coordinates: left eye center x30% y40.8%, right eye center x41% y42.3%, nose x34% y43.8%. Keep the original smile with a tiny adjustment and move the pupils a tiny amount toward the bottom of the eye for a glance down at the pages. Do not lower any facial features. Lift the cap and head about 0.9% of canvas height, the equivalent of just 3–4 pixels in a 372 px high panel. Preserve the exact orange colored-pencil grain, cream/green cap with left-pointing brim, warm beige wall and right bookshelf, and the blue book shape and white C++ lettering. Do not redraw the scene or make the eyes larger. No extra props.
```

## 配准与合成

`build.py` 以灰度边缘评分拟合全局缩放和位移，搜索 ±3% 缩放和 ±8 px 平移。表中的位移是原生像素，边缘代价为对各锚区加总的目标函数。两组锚区数量不同，分数按各自锚区解读。接位与落座两帧分别试过两组锚区，均得到同一配准结果，表中记录桌面附近锚区的分数。

| 素材 | 锚区 | 缩放差 | dx | dy | 边缘代价 |
| --- | --- | ---: | ---: | ---: | ---: |
| `A_sneak` | `ANCHORS` | 0% | 0 | 0 | 75.442 |
| `A_ko_dizzy` | `ANCHORS` | 0% | 0 | 0 | 74.697 |
| `A_ko_fall_out` | `ANCHORS` | 0% | 0 | 0 | 105.133 |
| `A_step_takeover` | `DESK_ANCHORS` | 0% | 0 | 0 | 76.078 |
| `A_settle_grab` | `DESK_ANCHORS` | 0% | 0 | 0 | 66.084 |
| `E_duck_gone` | `ANCHORS` | 0% | 0 | 0 | 101.171 |
| `E_seated_proud` | `DESK_ANCHORS` | +3% | +5 | +7 | 134.485 |
| `E_seated_blink` | `DESK_ANCHORS` | +3% | +5 | +7 | 131.677 |

动作仅用 Pillow 空间羽化蒙版和 `Image.composite` 装配。三个中段姿势共用书本块。滑落帧将后方角色左移 12 px，接位帧把帽和耳的局部块上移 9 px，眩晕帧把右爪移到书边外。桌面、灯和杯、右侧书堆以及动作蒙版以外的像素用原图硬保护。534 × 485 采用 `xMidYMin slice`，缩放后再覆回硬保护像素，避免 Lanczos 溢色。人物、表情、道具、星星和动作线均为 ImageGen 原件中的彩绘。

## 验证

- 五个新姿势均与 P0 和第 9.1 版结尾按 386 × 372 对照检查。接位帧中央只有一只仓鼠，身体约在 x205，帽顶约在 y124。落座帧帽顶比结尾高 4 px，左眼、右眼和鼻尖分别高 1、2、2 px。分镜式硬切保留了动作节奏。椅背露出面积随遮挡变化，蓝书在松手、无人和重新握住之间可见少量画笔轮廓差异。
- 第 022 帧与原始裁图 RGB 一致，旧版睁眼和闭眼结尾与对应的原生关键帧 RGB 一致。原生及显示尺寸的硬保护区相对 P0 均为 0 像素差异。
- APNG 为 534 × 485，204 帧，逐帧 `1/30 s`、`loop=0`，逐帧解码 RGB 与渲染一致。MP4 为 534 × 485、30 fps、204 帧、6.800 s，采用 `libx264 -crf 16`、`yuv444p`、`+faststart`。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播约 15.2 秒。184 张合成器截图全部与对应渲染 RGB 逐像素相同，连续观察到两轮完整的正向帧序。
- 运行 `python build.py` 可重建九张原生关键帧、九宫格、APNG 与 MP4。
