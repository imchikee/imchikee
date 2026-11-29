# Phase 6.7 · Act 6 · Study biology.

本轮修正 Phase 6.6 从第 062 帧起出现的身形拉长、右腮鼓包和小爪移到胸口的问题。喜悦段直接使用 P0 的胖圆身形，重绘范围收在脸部内侧，帽、双耳、腮缘、胸腹和扶显微镜的小粉爪取 P0 原像素。

| 帧段 | 仓鼠 | 发现泡 |
| --- | --- | --- |
| 000–021 | 原画（0.73 s 从容开场） | — |
| 022–026 | 调焦起势（仅小粉爪动，头部与脸部 100% 锁定 P0） | — |
| 027–046 | 单次从容调焦（仅小粉爪动，头部与脸部 100% 锁定 P0） | — |
| 047–051 | 调焦回稳（仅小粉爪动，头部与脸部 100% 锁定 P0） | — |
| 052–063 | 原画专注观察停顿（0.40 s） | — |
| 064–067 | 原画 | 小泡弹出 |
| 068–071 | 原画 | 细胞与金色 DNA（8 帧 ≈ 0.27 s 利落反应差） |
| 072–076 | 起笑（单向平滑起势） | 星芒闪亮 |
| 077–094 | 开心笑颜（稳定不抖） | 全尺寸发现泡 |
| 095–104 | 开心笑颜（稳定不抖） | 第二拍星芒 |
| 105–109 | 开心笑颜（稳定不抖） | 小泡收隐 |
| 110–116 | 开心笑颜余韵（约 1.33 s 总大笑时长，不再定格过久） | — |
| 117–134 | 温和收拢浅笑（`joy_in`，0.60 s 舒缓满足收尾） | — |

## 抖动与重复修复说明（2026-11-29 修订）

针对用户反馈「前面几帧有表情重复感、且仓鼠脸一直在抖」，直接定位并修改 [build.py](build.py)（未重生图）：
1. **前半段改为单次调焦 + 仅限手爪局部蒙版（`PAW_ONLY`）**：去掉此前 `focus_1 ↔ focus_2` 往返两次的重复切换，并把 `focus_1` / `focus_2` 的合成蒙版严格限定在小粉爪与调焦旋钮交界区（`y ≥ 514`），整个头部、眼镜、脸部毛纹与绿帽在 `000–061` 全程 100% 锁定 `P0` 零像素变化，彻底消除前半段脸部抖动。
2. **后半段移除 `joy_breathe` 纵向跳动**：原脚本里 `joy_smile`（`FACE_Y=+6`）切 `joy_breathe`（`FACE_Y=-3`）再切回 `joy_smile` 造成脸部在静止头壳里上下跳动 9 px。现停用 `joy_breathe`（原件保留于 `source/` 留档），并把 `joy_smile` 的 `FACE_Y` 收敛为 `+3`，`062–066` `joy_in` 后一气呵成稳稳停在 `joy_smile` 至 134 帧；APNG 体积随之从 1.91 MiB 降至 **797 KB**。

## 防变形与实播验证

- 对齐 [000 原画](keyframes/000-original.png)、[062 起笑](keyframes/062-joy_in.png)、[067 笑颜](keyframes/067-joy_smile.png) 和 [096 轻呼吸](keyframes/096-joy_breathe.png)，逐张检查 50% 叠图与并排图。绿帽顶、双耳、左右腮缘、胸腹及扶镜粉爪逐像素重合。轻呼吸仅在脸内下沉约 3 个原生像素，折合 534 宽预览约 2 px。
- 在 534 × 485 查看第 067 帧，眉弧、闭合弯眼和张开的笑口清楚可辨，小门牙与粉舌保留在原小鼻下方。目镜固定在原位，远侧镜片可见空间较窄，因此用近眼的同色笔触缩成一枚短弧，保留镜筒旁的一线暖色底毛。
- [build.py](build.py) 用 Pillow 合成两轨，沿用原导出流程。标题、DNA 海报、书堆、显微镜金属机身、试管、烧瓶、培养皿和蜡烛在原生和展示尺寸下通过逐帧固定区域零差分检查。第 000 帧等于 P0，第 134 帧停在无泡的笑颜。Phase 6.6 与 6.7 的第 000–061 帧解码 RGB 逐像素相同。
- [APNG](loop.png) 逐帧解码验证 534 × 485、135 帧、每帧 1/30 s、4.500 s、`loop=0`。[MP4](preview.mp4) 经 ffprobe 验证为 534 × 485、30 fps、135 帧、4.500 s。关键画面见[总览](key-moments.jpg)。
- 使用 Chrome 158.0.8127.36 在 534 × 485、DPR 1 下实播循环 APNG。87 张浏览器合成器截图全部与解码帧逐像素匹配，观察到三次回到 P0，其中两轮采样覆盖全部画面状态，包括发现泡收隐、轻呼吸和末姿。

## 八张原件

[focus_1](source/focus_1.png)、[focus_2](source/focus_2.png)、[bubble_in](source/bubble_in.png)、[bubble_show](source/bubble_show.png) 和 [bubble_sparkle](source/bubble_sparkle.png) 逐字节复制自 [Phase 6.6](../phase6.6/REPORT.md)。全尺寸发现泡的原生合成范围仍为 124 × 124 px。

三张新画稿由内置 ImageGen 编辑生成。起笑与开心笑颜以 P0 的 `(258, 216, 754, 628)` 裁切为目标。开心笑颜另以 [Phase 5.5 的笑口](../phase5.5/keyframes/054-aha-bulb-glow.png) 为比例参考。轻呼吸以新生成的开心笑颜为编辑目标。原件保留完整裁切，合成时只取脸内局部。

### [起笑](source/joy_in.png)

内置 ImageGen 原件 `exec-207f540e-42b4-458e-8c8c-b79206e5fdce.png`。

```text
Use case: precise-object-edit. First image is the edit target, a tight exact crop of a colored-pencil elderly hamster animation frame. Output the exact same framing and same aspect ratio. Trace the low wide head, both large round cheek borders, exact right cheek edge behind microscope, entire green cap and ears, the paw touching the microscope and the microscope hardware EXACTLY. Preserve pupil-free warmth, wax-pencil grain and colors. All changes are confined to eyes, brows, mouth and very subtle blush. Preserve pink nose registration and height. Fine circular black wire glasses same diameter, tilt and height, allow only a slight leftward shift. The fixed black eyepiece occludes part of the far circular lens: fit the far smiling eyelid entirely in the visible upper-left sliver of fur just to the left of the ocular, keep a small clean separation from the black microscope edge. Never paint over the ocular, no whites or pupils. Ease in to the smile: move wire glasses about 2 to 3 px left at 534-wide panel scale. Make the near dark eyelid a clean arched happy crease with a relaxed brow. Give the little mouth corner a clear lift and just start opening the little mouth under the pink nose. Keep expression intermediate and fur exactly aligned.
```

### [开心笑颜](source/joy_smile.png)

内置 ImageGen 原件 `exec-46388c10-645e-42ab-85a9-9ec788f88aff.png`。

```text
Use case: precise-object-edit. First image is the edit target, a tight exact crop of a colored-pencil elderly hamster animation frame. Output the exact same framing and same aspect ratio. Trace the low wide head, both large round cheek borders, exact right cheek edge behind microscope, entire green cap and ears, the paw touching the microscope and the microscope hardware EXACTLY. Preserve pupil-free warmth, wax-pencil grain and colors. All changes are confined to eyes, brows, mouth and very subtle blush. Preserve pink nose registration and height. Fine circular black wire glasses same diameter, tilt and height, allow only a slight leftward shift. The fixed black eyepiece occludes part of the far circular lens: fit the far smiling eyelid entirely in the visible upper-left sliver of fur just to the left of the ocular, keep a small clean separation from the black microscope edge. Never paint over the ocular, no whites or pupils. Second image is only a reference for delicate mouth proportions, pencil style and incisors. The hamster is quietly delighted. Move the two fine circular rims about 4–5 pixels to the left at 534-wide panel scale, with zero vertical displacement. Draw two distinct upturned closed eyelid arcs ^^, a strong near arc in the large round lens and a smaller far arc to the left of the fixed eyepiece. Lift both brows gently. Small rosy blush. Under the exact original small pink nose, draw a compact, obvious open smiling mouth, small narrower vertical oval with upturned corners, little paired ivory incisors and a tiny rosy tongue. No wide grin or alteration to snout shape.
```

### [轻呼吸](source/joy_breathe.png)

内置 ImageGen 原件 `exec-a60e4a4c-f25c-4813-951e-163ff8d657b8.png`。

```text
Use case: precise-object-edit. Edit this exact colored-pencil animation crop into the adjacent breathing cel. Pixel-trace framing, exact rigid low wide round hamster, cap, ears, cheek outlines, left and right thin round spectacle frames, microscope and attached pink paw. Keep the same dark clearly closed ^ ^ smile arcs with no whites, subtle warm blush, and identical open compact mouth showing paired incisors and pink tongue. Only make a very subtle relaxed breath: move the features of the face downward together by about five output pixels (equivalent to 2 px at animation scale) while preserving the geometry and local pencil texture. Make sure the tiny far eye arc still has a visible strip of tan fur separating it and the dark left edge of the microscope ocular. Still character facing in the exact same direction, unchanged nose and mouth sizes, unchanged colors. Keep all the artwork outside the central facial expression exactly aligned.
```
