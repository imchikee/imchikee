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

## 当前状态

2026-12-01 用户已确认整体九幕播放效果无大问题（部分微细节留待后续打磨），并决定**弃用浅色预览与浅色首屏**：
- 已移除 `preview-light.html`、`github/preview-light.html`、`github/assets/hero-light.*`、`github/assets/hero-mobile-light.*` 及旧 9 帧静态 `hero-*.gif`；
- [index.html](../index.html) 与 [github/index.html](../github/index.html) 默认均为深色方案，[github/README.md](../github/README.md) 统一使用 `hero-dark.webp`（桌面 `4.37 MB`）与 `hero-mobile-dark.webp`（移动 `3.52 MB`）。
- 根目录正式 `README.md`、`assets/` 与 `main` 分支保持未改动，待用户明确授权上线发布时再同步最新 `origin/main` 贡献蛇并替换发布。
