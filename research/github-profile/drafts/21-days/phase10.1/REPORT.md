# Phase 10.1 · 全九幕整合与 GitHub 主页预览导出

> 日期：2026-12-01 · 工作分支：`work/profile-development` · 根目录 `README.md` 与 `main` 均未替换。

## 阶段目标

全部九幕独立动画原型均已通过用户视觉确认（第 1–3 幕于 Phase 3.12 定稿，第 4–9 幕分别于 `phase4.2` / `phase5.5` / `phase6.7` / `phase7.8` / `phase8.3` / `phase9.4` 定稿）。本阶段完成：

1. 将第 4–9 幕无损去重打包为轻量 WebP 拼图图集与帧表（`acts-4-to-9/`），逐帧字节无损校验 100% 匹配各幕已定稿 `loop.png`。
2. 保持第 1–3 幕画幅、代码与切点（`0.00 / 3.20 / 6.40 / 10.30 s`）零改动，将第 4–9 幕接入整页播放器（`story.js`、`build.py`、`index.html`、`preview-light.html`、`preview-dark.html`），实现完整 **39.90 秒**九幕连续动画播放。
3. 导出零 JS 依赖的 **39.90 秒九幕连续动画 WebP 首屏横幅**（`github/assets/hero-*.webp`，浅色/深色 × 桌面/移动端，单张均控制在 `3.5–4.4 MB` 以内，低于 GitHub Camo 5 MB 上限）及桌面浅/深色 39.90 s MP4 审阅视频。

## 第 4–9 幕无损运行图集清单（`acts-4-to-9/`）

由 [prepare.py](../acts-4-to-9/prepare.py) 从各幕已认可 `loop.png` 去重打包，经逐帧 RGB 字节回读零误差校验：

| 幕 | 来源定稿目录 | 帧数 / 时长 | 唯一帧数 | 图集尺寸（5 列） | 文件与体积 | SHA256 |
| --- | --- | --- | ---: | --- | --- | --- |
| 4 | `phase4.2/` (`14b2d0f`) | 126f / 4.20 s | 19 | `2670 × 1940` | [act4.webp](../acts-4-to-9/act4.webp)（3.42 MB） | `4e5f76a044f087b7c036a4e66ee6c5d0516e1761bc014b287067a2d48efcaaa6` |
| 5 | `phase5.5/` (`b0198b5`) | 135f / 4.50 s | 20 | `2670 × 1940` | [act5.webp](../acts-4-to-9/act5.webp)（3.29 MB） | `75d8a751a4488bbe458e229eb5a6142fd66004434deda1c47fc30f3e669853cd` |
| 6 | `phase6.7/` (`1394e27`) | 135f / 4.50 s | 11 | `2670 × 1455` | [act6.webp](../acts-4-to-9/act6.webp)（1.87 MB） | `5ed53f73b866361b6ef16dcf002237a3bc94b8431c449af96c1029f66467ee00` |
| 7 | `phase7.8/` (`57f47fc`) | 138f / 4.60 s | 11 | `2670 × 1455` | [act7.webp](../acts-4-to-9/act7.webp)（3.30 MB） | `d4664dcea4b456d1c9041c12692e313722c6e346d3b5f6fdbc6a036e7a79abd2` |
| 8 | `phase8.3/` (`2ff485a`) | 150f / 5.00 s | 24 | `2670 × 2425` | [act8.webp](../acts-4-to-9/act8.webp)（4.66 MB） | `df06099ce095205846b56c05c3f84856f45a5e831c20437acb5252087b8db314` |
| 9 | `phase9.4/` (`a231cba`) | 204f / 6.80 s | 12 | `2670 × 1455` | [act9.webp](../acts-4-to-9/act9.webp)（3.26 MB） | `231669dd7a2e21d115bb382d07e2700da9d12292f725adea06698e9c2bb41458` |

运行时脚本：[manifest.js](../acts-4-to-9/manifest.js)（`d9cfbde6…`）· [shot.js](../acts-4-to-9/shot.js)（`87a02264…`）· [story.js](../story.js)（`0dcf5233…`）。

## 便携零 JS 动图导出（`github/assets/hero-*.webp`）

由 [render_deliverables.py](render_deliverables.py) 将全片 1197 帧（39.90 s @ 30 fps）合并为 **251 个变帧率视觉驻留段**，以全 24 位色 WebP（`quality=80`, `loop=0`）合成到 Chrome 实渲的 GitHub Profile 首屏框内：

| 文件 | 尺寸 | 帧段 / 时长 | 体积 | SHA256 |
| --- | --- | --- | ---: | --- |
| [hero-light.webp](../github/assets/hero-light.webp) | `900 × 480` | 251 VFR / 39.90 s | `4.38 MB` | `76b1749c4ad0cbedf19fc14207027ad2da8fad549416c6d10b21099535ef746b` |
| [hero-dark.webp](../github/assets/hero-dark.webp) | `900 × 480` | 251 VFR / 39.90 s | `4.37 MB` | `fac45930e47cbe43c192b06f1c35f26c4d0a3194ce549f4fc062eda326682ede` |
| [hero-mobile-light.webp](../github/assets/hero-mobile-light.webp) | `448 × 676` | 251 VFR / 39.90 s | `3.53 MB` | `08a33525eb5172dc57e6c5469625fcc91394cfef5a60294694897cfb16eea470` |
| [hero-mobile-dark.webp](../github/assets/hero-mobile-dark.webp) | `448 × 676` | 251 VFR / 39.90 s | `3.52 MB` | `068f9faefd2032fb1802d96a12754bd67bc51d72e16ad8544ba197e82cb69424` |

## 验证结果与审阅证据

- **本地 Chrome 实测（[verify_chrome.mjs](verify_chrome.mjs)）**：`preview-light.html` 与 `preview-dark.html` 在桌面（1440 px）与移动端（520 px）全部 9 幕 `readyState === true`、`failedState === false`，控制台 0 报错；全部 9 幕峰值时刻实渲 `<canvas>` 无裁切错位，切点严格锁定 `0.00 / 3.20 / 6.40 / 10.30 / 14.50 / 19.00 / 23.50 / 28.10 / 33.10 / 39.90 s`。
- **审阅产物**：
  - 全九幕浅色首屏连播视频：[full-9-acts-hero-light.mp4](full-9-acts-hero-light.mp4)（2.60 MB，39.90 s）
  - 全九幕深色首屏连播视频：[full-9-acts-hero-dark.mp4](full-9-acts-hero-dark.mp4)（2.60 MB，39.90 s）
  - 九幕实渲峰值对照图：[9-acts-contact-sheet.jpg](9-acts-contact-sheet.jpg)
  - 整页主页截图：[桌面浅色](profile-desktop-light.png) · [桌面深色](profile-desktop-dark.png) · [移动浅色](profile-mobile-light.png) · [移动深色](profile-mobile-dark.png)
  - 交互预览页：[index.html](../index.html) · [preview-light.html](../preview-light.html) · [preview-dark.html](../preview-dark.html)
  - 零 JS README 动图预览页：[github/index.html](../github/index.html) · [github/preview-light.html](../github/preview-light.html) · [github/preview-dark.html](../github/preview-dark.html)

## 当前状态（纯矢量 SVG 首屏升级）

2026-12-01 按用户审阅意见完成三项最终打磨，并在本地 Chrome 2× 高分屏下实测通过（桌面深色、浅色访客模拟、移动深色）：
1. **首屏升级为纯矢量圆角 SVG + 内嵌 39.90 秒九幕动画 WebP**（[build_svg_hero.py](build_svg_hero.py)）：
   - [hero-dark.svg](../github/assets/hero-dark.svg)（`900 × 495`，`4.40 MB`，`q=74`，`rx=12` 圆角卡片，SHA256 `c60b66f908fa…`）
   - [hero-mobile-dark.svg](../github/assets/hero-mobile-dark.svg)（`448 × 652`，`4.16 MB`，`q=78`，`rx=12` 圆角卡片，SHA256 `8d8a5ed12f3b…`）
   - 降级静图：[hero-dark-still.svg](../github/assets/hero-dark-still.svg)（`78.3 KB`）· [hero-mobile-dark-still.svg](../github/assets/hero-mobile-dark-still.svg)（`64.2 KB`）
   - 已清理旧的位图 `hero-*.webp`、`hero-*-still.png`、`hero-card*` 冗余文件；左侧文字在高分屏下纯矢量锐利，浅色访客视角自动呈现圆角深色卡片（见 [浅色访客实测图](profile-github-light-visitor.png) · [桌面深色整页](profile-github-desktop-dark.png) · [移动深色整页](profile-github-mobile-dark.png)）。
2. **首屏下方彻底留白 + 自包含九格漫画收进页底折叠块**：
   - 去掉首屏下方的独立出处小字；在页底 `<details>About those 21 days…</details>` 中收纳原作致谢与 `Read the comic`，指向自包含高清九格图 [comic-21-days.webp](../github/assets/comic-21-days.webp)（`1254 × 1254`，`669.8 KB`，SHA256 `5e523a5f3567…`，已合并第 5–6 格修订与第 8 格修耳版）。
3. **2026-12-02 GitHub 线上实测与深浅自适应终稿升级**：
   - 在真实 GitHub 网页实测 `0ab3b74` 分支预览页，确认 `hero-dark.svg`（桌面）与 `hero-mobile-dark.svg`（`390×844` 移动端）经 GitHub `/raw/` 路径加载，内嵌 39.90 s 动画 WebP 均正常连续播放（非静态化），页底 `<details>` 与 `Read the comic` 跳转 `comic-21-days.webp` 均正常。
   - 按用户在 GitHub 浅色主题下的实看反馈，完成两项精简与主题统一升级（[build_svg_hero.py](build_svg_hero.py) `--retemplate` 复用原 WebP 无重编码）：
     - 去除首屏左侧冗余的 `C++ IN 21 DAYS` 与 `Still learning.`，仅保留 `HELLO, I'M` / `Chikee.` / `Software, close to the system.` 三层并重新垂直居中。
     - 改为透明底 + 补齐浅色自适应版（`hero-light.svg` `4.40 MB` / `hero-mobile-light.svg` `4.16 MB` 及 `-still.svg`），漫画框加 `1 px` 细边（浅色 `#dbe6e0`、深色 `#30363d`），通过 `<picture>` 与页面下方组件保持一致的深浅主题切换（实渲对照见 [浅色桌面](preview-light-desktop-v2.png) · [深色桌面](preview-dark-desktop-v2.png) · [浅色移动](preview-light-mobile-v2.png)）。
4. **2026-12-02 四象限异色主题防翻车修复（圆角同色底板）**：
   - 修复线上复测发现的「系统深色 + GitHub 手动浅色」下透明底深色 SVG 浅字隐身问题：在 [build_svg_hero.py](build_svg_hero.py) 中为深色 Hero 增加 `<rect ... rx="12" ry="12" fill="#0d1117"/>`、浅色 Hero 增加 `<rect ... rx="12" ry="12" fill="#ffffff"/>`，桌面文字左坐标按 `tools`/`workbench`（`25 / 1150 × 900 = 19.6 px`）校准为 `x="19.5"` / `Chikee.` `x="16.5"` / `x="19"`（Chrome 实测三行渲染左边距 `19.75–20.00 px`，与 `tools` `20.00–20.50 px` 对齐）、漫画框四周等距留 `14 px` 内缩（`rx="8"`），移动端文字内边距 `22 px`（实测 `22.60 px`，与 `tools-mobile` `22.60 px` 齐平）、画幅 `448 × 586` 并通过 `--retemplate` 重生全部 8 个 `hero-*.svg`；同步为 `tools-{dark,mobile-dark}.svg` 加 `#0d1117` 圆角底、为 `tools-{light,mobile-light}.svg` 加 `#ffffff` 圆角底（`rx="12"`）。
   - 同色主题下与页面背景无缝融为一体，异色交叉时自动呈现圆角高对比卡片（本地 Chrome 2× 四象限对照见 [桌面四象限](preview-quadrants-desktop-v3.png) · [移动端三态](preview-quadrants-mobile-v3.png)）。
   - 下一步：经用户确认 diff 后提交推送至 `work/profile-development` 在真实 GitHub 网页复验，再单独开启 `main` 发布。
