# Phase 9.1 · Act 9「Take your own place.」

## 原画与取景

底板 P0 取自九格原图 `hamster-storyboard-v1.png`（1254 × 1254），原生框为 `[846, 827, 386, 372]`。年轻的橘白仓鼠在前排捧着蓝色 `C++` 硬壳书。戴同款绿白卡车帽的未来自己在后排，左侧台灯把暖光投向两只仓鼠。原作以替换年轻自己收尾，本幕用星芒、矮身溜走和接位完成同一个笑点。

沿用 `story.js` 第 9 幕的 6.800 秒和 `xMidYMin slice`。宽度放大至 534 像素后顶部对齐，可见原生高度为 350.58 像素。角色、帽耳、双爪和蓝书均在显示范围内。

## 动作节奏

| 帧（含首尾） | 起始时间 | 姿势 |
|---|---:|---|
| 000–023 | 0.000 s | P0，建立两只仓鼠与蓝书的位置 |
| 024–037 | 0.800 s | `E_shock_peak`，前排微抬，圆嘴受惊，黄色四角星闪现 |
| 038–047 | 1.267 s | `E_duck_start`，年轻自己矮身，未来自己收起道具、探爪准备接书 |
| 048–057 | 1.600 s | `E_duck_gone`，年轻自己溜出画面，未来自己坐进前排，小气团短暂停留 |
| 058–065 | 1.933 s | `E_settle_in`，坐稳并垂眼读书 |
| 066–113 | 2.200 s | `E_seated_proud`，双爪捧书，睁眼微笑 |
| 114–120 | 3.800 s | `E_seated_blink`，双眼弯成笑眼 |
| 121–165 | 4.033 s | 回到 `E_seated_proud`，保留喜剧停顿 |
| 166–171 | 5.533 s | 回到 `E_settle_in` |
| 172–177 | 5.733 s | 回到 `E_duck_gone` |
| 178–183 | 5.933 s | 回到 `E_duck_start` |
| 184–203 | 6.133 s | P0，归位并与循环首帧衔接 |

## ImageGen 原件

使用内置 ImageGen 的 `precise-object-edit` 提示。P0 经 Lanczos 放大四倍至 1544 × 1488，作为受惊、下蹲、接位和得意四个姿势的编辑目标。坐稳与笑眼以入选的得意姿势原件为编辑目标，便于保持帽耳、书和爪的位置。`source/` 保存生成原件的逐字节副本。

| 仓库文件 | ImageGen 原文件 |
|---|---|
| `source/E_shock_peak.png` | `exec-e49896e4-da37-4cf6-86f9-2a87ce82827e.png` |
| `source/E_duck_start.png` | `exec-45993bd5-f937-45bc-bd9f-f1b3ebd9fa38.png` |
| `source/E_duck_gone.png` | `exec-68488e61-4450-4497-b4cf-8f17e893bcf2.png` |
| `source/E_settle_in.png` | `exec-f16772f1-ec72-4607-818f-aea1d8025bc2.png` |
| `source/E_seated_proud.png` | `exec-ee7c3fd8-80bb-4e7e-b126-63bce712652c.png` |
| `source/E_seated_blink.png` | `exec-fbf22389-ea58-4792-8308-228c7abbf13e.png` |

<details>
<summary>实际使用的 ImageGen 提示词</summary>

### E_shock_peak

```text
Use case: precise-object-edit. Image 1 is the exact full-panel edit target, a warm granular colored-pencil and watercolor hamster storyboard panel. Return a single full panel, same framing, original nearly square aspect ratio and all borders. Preserve the top DAY 21 / Take your own place. heading, wall papers, original left green lamp and fixed warm yellow light edge, pencil cup, right shelving and book pile, desk edge, papers and open notebook exactly where they are. Repaint only the hamsters, their blue book and very local marks; where a silhouette disappears, restore the existing wall/shelf grain and line directions. Keep the same hamster identity from image 1: exact round orange-and-cream cheek volume and ear placement, small muzzle, pink ears, tiny nose, sketchy orange pencil hatching and exact green and cream trucker cap with viewer-left brim. The original blue open hardcover stays in the original lower-center position, with large cream letters reading exactly C++ (C, plus, plus). Use the same loose line weights and muted palette, no digital gloss or outlines. All action stays above native y=335 on the 386×372 crop. Wholesome harmless stage comedy, no contact, injuries or blood. The front hamster rises a tiny amount up and left in comic surprise, just a few native pixels. Open its mouth to a small round O, slightly perk its ears and lift its blue C++ book a few pixels with both paws holding it exactly as in the reference. The rear hamster makes the smallest serious forward lean, holding its stationary tiny silver stage prop back; paint one quick, simple yellow four-point sparkle in the space between the hamsters, clearly a magic cartoon accent in midair. Preserve the original facial style. Exactly two hamsters.
```

### E_duck_start

```text
Use case: precise-object-edit. Image 1 is the exact full-panel edit target, a warm granular colored-pencil and watercolor hamster storyboard panel. Return a single full panel, same framing, original nearly square aspect ratio and all borders. Preserve the top DAY 21 / Take your own place. heading, wall papers, original left green lamp and fixed warm yellow light edge, pencil cup, right shelving and book pile, desk edge, papers and open notebook exactly where they are. Repaint only the hamsters, their blue book and very local marks; where a silhouette disappears, restore the existing wall/shelf grain and line directions. Keep the same hamster identity from image 1: exact round orange-and-cream cheek volume and ear placement, small muzzle, pink ears, tiny nose, sketchy orange pencil hatching and exact green and cream trucker cap with viewer-left brim. The original blue open hardcover stays in the original lower-center position, with large cream letters reading exactly C++ (C, plus, plus). Use the same loose line weights and muted palette, no digital gloss or outlines. All action stays above native y=335 on the 386×372 crop. Wholesome harmless stage comedy, no contact, injuries or blood. Clear downward motion keyframe: the front reader swiftly ducks toward viewer-left behind the desk. Its whole hat and whole head move DOWN by 35 native pixels and slightly LEFT, its muzzle and mouth partially occluded by the blue book, just its cap, slightly worried wide-open eyes, ears and upper cheeks above the book. Keep the C++ book upright in the same coordinates and size; leave a single small front paw on its left edge. The rear hamster, the same individual, has already tucked its silver stage prop out of sight. Lean it down and slightly forward, with two small paws starting to reach for the book. No star now. Exactly two hamsters with visibly distinct silhouettes.
```

### E_duck_gone

```text
Use case: precise-object-edit. Image 1 is the exact full-panel edit target, a warm granular colored-pencil and watercolor hamster storyboard panel. Return a single full panel, same framing, original nearly square aspect ratio and all borders. Preserve the top DAY 21 / Take your own place. heading, wall papers, original left green lamp and fixed warm yellow light edge, pencil cup, right shelving and book pile, desk edge, papers and open notebook exactly where they are. Repaint only the hamsters, their blue book and very local marks; where a silhouette disappears, restore the existing wall/shelf grain and line directions. Keep the same hamster identity from image 1: exact round orange-and-cream cheek volume and ear placement, small muzzle, pink ears, tiny nose, sketchy orange pencil hatching and exact green and cream trucker cap with viewer-left brim. The original blue open hardcover stays in the original lower-center position, with large cream letters reading exactly C++ (C, plus, plus). Use the same loose line weights and muted palette, no digital gloss or outlines. All action stays above native y=335 on the 386×372 crop. Wholesome harmless stage comedy, no contact, injuries or blood. The front hamster has completely ducked behind the desk out of sight. The rear hamster has moved diagonally forward-left and down into exactly the former front reader's space. Keep the single hamster centered over the unchanged blue C++ book, holding both outer edges with two paws; rounded cheeks and ear/cap silhouette should exactly match the former front hamster's scale and location, give it the mildly focused face of the rear hamster with bright open eyes and relaxed brows. No stage prop. Paint a very small and faint pencil motion puff just to the left of the hamster where the original surprise lines were. Cleanly restore the wall and right wood shelves exactly behind the entire former rear hamster silhouette, keep right stack stable. Exactly one hamster, two paws, one cap.
```

### E_seated_proud

```text
Use case: precise-object-edit. Image 1 is the exact full-panel edit target, a warm granular colored-pencil and watercolor hamster storyboard panel. Return a single full panel, same framing, original nearly square aspect ratio and all borders. Preserve the top DAY 21 / Take your own place. heading, wall papers, original left green lamp and fixed warm yellow light edge, pencil cup, right shelving and book pile, desk edge, papers and open notebook exactly where they are. Repaint only the hamsters, their blue book and very local marks; where a silhouette disappears, restore the existing wall/shelf grain and line directions. Keep the same hamster identity from image 1: exact round orange-and-cream cheek volume and ear placement, small muzzle, pink ears, tiny nose, sketchy orange pencil hatching and exact green and cream trucker cap with viewer-left brim. The original blue open hardcover stays in the original lower-center position, with large cream letters reading exactly C++ (C, plus, plus). Use the same loose line weights and muted palette, no digital gloss or outlines. All action stays above native y=335 on the 386×372 crop. Wholesome harmless stage comedy, no contact, injuries or blood. Replace the original two hamsters with ONE hamster in precisely the original front reader outline, same warm orange pencil fur, creamy round cheeks, same cap and ears and same two small pink-cream paws exactly holding the original open blue C++ book in the original position. Leave the book itself, book angles, pages, fingers and C++ lettering as close to pixel-for-pixel as possible. Replace the front reader’s surprised mouth and brow with a small self-satisfied soft smile and bright open eyes, quietly proud, no exposed teeth. Gaze slightly down towards book. Completely erase rear hamster and its props; continue the wood shelf crossbars and books behind it and the beige paper-textured wall at left. Keep the restored shelf understated and slightly out of focus like existing background. Erase original surprise marks. The extra background space is vacant. Exactly one reader with two paws and one cap.
```

### E_settle_in

```text
Use case: precise-object-edit. Image 1 is the exact full-panel edit target from a hand-painted colored-pencil animation. Return the exact same single full panel and framing, same single orange-and-cream hamster, same round cheeks, matching orange pencil hatching, ear placement, green and cream trucker cap with viewer-left brim. SAME book, both paws, and verbatim C++ lettering. Preserve all background including the restored shelf, wall, lamp, props and title exactly like image 1. Paint only the just-before-smile animation pose in the reader's face. It has just caught and steadied the book, and is looking slightly lower into its pages with round open attentive dark eyes, a small peaceful nearly neutral mouth and gently relaxed brow, before its slight smile appears. The gaze should feel awake, open and focused. A tiny downward tilt of the muzzle while keeping the top cap outline, ears, cheeks, body and paws exactly registered to Image 1. Only one hamster, no props other than the book, no shine or added effects.
```

### E_seated_blink

```text
Use case: precise-object-edit. Perform an ultra-local animation keyframe edit of Image 1, the exact full-panel colored-pencil hamster edit target. Keep the full framing, background and character silhouette the same. Absolutely preserve exact hat geometry (green and cream, brim pointing viewer-left), same pink round ears, same fur and muzzle width, small pleased smile, paws and same blue hardcover reading exactly C++. Change ONLY the two eye drawings within the small face area, in matching pencil. The hamster is briefly making a warm closed-eye smile: each completely closed eye is a clean small upside-down U arch like ∩, like ^^ curved happy crescents, with no iris or white visible. Both happy arcs peak in the center and descend at both ends, in the exact same eye sockets. Very slightly dip the pink nose/muzzle by 1–2 native pixels if needed for the contented tiny nod. Keep the existing eyebrows gentle and keep everything else pixel-matched, especially restored shelves and all texture and lighting.
```

</details>

## 配准与遮罩

`build.py` 使用固定物件边缘搜索整张原件的统一缩放（±3%）和位移（各轴 ±8 原生像素）。受惊、下蹲及接位使用标题、墙面草图、灯、笔筒、右侧书堆的边缘，三张最佳配准均为 `(0%, 0, 0)`。静坐三张使用桌面附近的笔筒、摊开本子、纸张与右侧书堆，得意与笑眼均取 `(+3%, +5, +7)`，坐稳取 `(+3%, +5, +8)`。

动区包含双角色原有轮廓、移动后的姿势与蓝书。标题、上方书架、台灯与光束边缘、笔筒、右侧书堆、摊开本子和桌面底沿由原画保留。接位原件补绘了未来仓鼠离开后露出的右侧书架与木墙。静坐共用这张背景，得意姿势的轮廓包含原气团的位置，采用原件里的干净墙纹覆盖。坐稳和笑眼只取两张 ImageGen 局部重绘中的完整面部表情区，保留得意姿势的帽耳、书本和双爪。羽化限制在空间遮罩内部，星芒、气团和闭眼弧线来自 ImageGen。所有时间采样按关键姿势直接切换。

使用 Pillow 和 FFmpeg，运行 `python3 build.py` 复现八张原生关键帧和三个预览文件。

## 自检

- 逐张对照 P0 和关键时刻图。两只仓鼠沿用左向帽檐、绿白帽、圆耳、橘白圆腮和彩铅笔纹。四角星明亮干脆，小气团只在接位时出现。退出后画面只留一只仓鼠；补绘书架和墙面连续，书封 `C++` 可辨，未见血腥元素、残留角色轮廓或多余肢体。
- 坐稳时的视线下移，嘴部贴近书页上沿。眨眼以两道完全闭合的笑弧表现，轻点头主要由口鼻变化传达。矮身到接位用两个离散姿势交代，循环复位能看见短促的倒放式节拍。
- 原生合成与显示取景的非遮罩区和硬保护区与对应 P0 均为 0 像素差。第 000 和 203 帧在各自尺寸下都与 P0 逐像素一致。
- APNG 的 204 帧逐帧解码与导出前 RGB 一致，每帧精确为 1/30 秒，循环标记为 0。FFprobe 确认 MP4 为 534 × 485、30 fps、204 帧、6.800 秒。
- 本地 Chrome 158.0.8127.36 以 534 × 485、DPR 1 实播 14.935 秒。164 张原尺寸取样截图均逐像素匹配 APNG 中的姿势。两轮都按顺序看到星芒、下蹲、接位、捧书微笑、笑眼和归位。先后两只仓鼠的位置变化清楚，笑眼后的静坐留足了阅读时间。
