# 21 Days 仓鼠动画 · 项目状态总览（Phase 10.1）

> 本文档是 `research/github-profile/drafts/21-days/` 的**项目当前状态事实来源**（核定日期：2026-12-01，Phase 10.1）。仓库：`imchikee/imchikee`，工作分支：`work/profile-development`，第 1–3 幕基线：`fbf691b`（Phase 3.12），第 4–9 幕全部独立定稿并已完成整页 39.90 秒九幕连续整合与零 JS WebP 首屏导出（Phase 10.1）。线上 `origin/main` 持续由 GitHub Actions 自动更新贡献蛇；工作分支未合入 `main`，根目录 `README.md` 与其他线上资产在用户确认发布前保持不替换。

## 项目三事实来源

后续所有维护、协作与发布推进统一以下列三类文档为唯一事实来源：

1. **[PROJECT_STATUS.md](PROJECT_STATUS.md)**（本文件）：回答**项目现在做到哪里了**（故事结构、九幕进度、运行架构、基线提交、验收边界与下一阶段入口）。
2. **[ASSET_MANIFEST.md](ASSET_MANIFEST.md)**：回答**哪些素材正在使用、哪些已经认可**（第 1–9 幕运行资产、原始参考原件、素材来源、尺寸、SHA256 与验收范围）。
3. **`phase*/REPORT.md`**：回答**每个阶段具体做了什么、如何验证、最终结果是什么**（[3.12](phase3.12/REPORT.md) · [3.13](phase3.13/REPORT.md) · [4.2](phase4.2/REPORT.md) · [5.5](phase5.5/REPORT.md) · [6.7](phase6.7/REPORT.md) · [7.8](phase7.8/REPORT.md) · [8.3](phase8.3/REPORT.md) · [9.4](phase9.4/REPORT.md) · [10.1](phase10.1/REPORT.md)）。

其他历史笔记与过程目录（如 `NOTES.md`、`writing-motion/`、`scratch/`、`acting/`、`model/`、`style-match/` 及未采用的中间试稿目录）仅保留作历史依据或辅助产物，不作为当前状态与验收判断依据。

## 项目目标与整体故事结构

- **项目目标**：为个人 GitHub Profile 首屏打造一套绘本手绘风格的连续角色动画，在保证深浅主题兼容与桌面/移动端一致画幅的前提下，将九格静态漫画完整升级为连续动作演出；整页效果获用户确认后再导出同步至线上主页。
- **整体故事结构**：改编自 [Abstruse Goose #249](https://abstrusegoose.com/249)（“Teach Yourself C++ in 21 Days”），以戴绿帽的仓鼠为主角，分 **9 幕**讲述“21 天学会 C++”的荒诞长旅：初学语法（第 1 幕）→ 深入笔记（第 2 幕）→ 动手做项目（第 3 幕）→ 协作学习（第 4 幕）→ 研习物理与生物（第 5–6 幕）→ 研制返老还童药剂（第 7 幕）→ 穿越时空回到第 21 天（第 8 幕）→ 取代年轻的自己完成“21 天学会 C++”（第 9 幕）。

## 九幕当前状态

整页播放器总时长 **39.90 秒**，统一采用 **`534 × 485`** 纯彩绘满幅舞台（桌面实际显示 `528 × 479.55` CSS px，移动端 `317 × 287.91` CSS px）。**全部第 1–9 幕均为 Canvas 实时连续动作**，备用 SVG 仅在加载中或异常时兜底；按用户 2026-12-01 决策，已移除浅色预览，默认统一采用深色方案。[整页预览（深色）](index.html) · [深色预览](preview-dark.html) · [零 JS README 预览（深色）](github/index.html) · [时间轴源码](story.js)

| 幕 | 标题 | 全局时间窗 | 时长 | 当前实现 | 验收与采用状态 |
| --- | --- | --- | --- | --- | --- |
| 1 | `Days 1–10: The basics.` | `0.00–3.20 s` | `3.2 s` | Canvas 阅读动作（[reading-shot.js](reading-shot.js)） | 已认可（2026-11-03 阶段确认；Phase 3.11 满幅裁切通过） |
| 2 | `Days 11–21: More C++.` | `3.20–6.40 s` | `3.2 s` | Canvas V3 眨眼（[frames-hd.webp](second-act-v3/frames-hd.webp) + [shot.js](second-act-v3/shot.js)） | 已认可（Phase 3.12 运行图集通过视觉验收） |
| 3 | `Days 22–697: Build things.` | `6.40–10.30 s` | `3.9 s` | Canvas 编码、前爪轻触与眼部微动（[building-motion/shot.js](building-motion/shot.js)） | 已认可（Phase 3.12 完整构图延展与动作通过视觉验收） |
| 4 | `Days 698–3648: Learn together.` | `10.30–14.50 s` | `4.2 s` | Canvas 无损去重图集（[act4.webp](acts-4-to-9/act4.webp)，源自 `phase4.2/` `14b2d0f`） | 已认可（2026-12-01 用户确认；19 唯一帧 / 126f） |
| 5 | `Days 3649–7781: Study physics.` | `14.50–19.00 s` | `4.5 s` | Canvas 无损去重图集（[act5.webp](acts-4-to-9/act5.webp)，源自 `phase5.5/` `b0198b5`） | 已认可（2026-11-29 用户确认；20 唯一帧 / 135f） |
| 6 | `Days 7782–14611: Study biology.` | `19.00–23.50 s` | `4.5 s` | Canvas 无损去重图集（[act6.webp](acts-4-to-9/act6.webp)，源自 `phase6.7/` `1394e27`） | 已认可（2026-11-30 用户确认；11 唯一帧 / 135f） |
| 7 | `Day 14611: Reverse aging.` | `23.50–28.10 s` | `4.6 s` | Canvas 无损去重图集（[act7.webp](acts-4-to-9/act7.webp)，源自 `phase7.8/` `57f47fc`） | 已认可（2026-11-30 用户确认；11 唯一帧 / 138f） |
| 8 | `Day 14611 to day 21: Go back.` | `28.10–33.10 s` | `5.0 s` | Canvas 无损去重图集（[act8.webp](acts-4-to-9/act8.webp)，源自 `phase8.3/` `2ff485a`） | 已认可（2026-11-30 用户确认；24 唯一帧 / 150f） |
| 9 | `Day 21: Take your own place.` | `33.10–39.90 s` | `6.8 s` | Canvas 无损去重图集（[act9.webp](acts-4-to-9/act9.webp)，源自 `phase9.4/` `a231cba`） | 已认可（2026-12-01 用户确认；12 唯一帧 / 204f） |

## 整页整合与下一阶段入口（Phase 10.1）

- **整页整合状态**：第 1–9 幕已全部接入 [index.html](index.html) / [preview-dark.html](preview-dark.html)（39.90 s 连续动作），[github/](github/) 首屏升级为**同色圆角底板（`#0d1117` / `#ffffff`，`rx=12`）深/浅主题自适应纯矢量 SVG**（`hero-dark.svg` / `hero-light.svg` 各 `4.40 MB`，`hero-mobile-dark.svg` / `hero-mobile-light.svg` 各 `4.16 MB`，内嵌 39.90 s 九幕动画 WebP，仅留三层介绍且与 `tools` 首列 `x="25"` 齐平；`tools-*.svg` 亦补齐同色圆角底板以防异色主题下文字隐身）+ 自包含九格漫画单图 `comic-21-days.webp`（出处与 `Read the comic` 收进页底 `<details>` 折叠块）；本地 Chrome 2× 四象限（常规深/浅 + 异色交叉）实渲通过，待确认后推送至 `work/profile-development` 线上复验，再单独同步至 `main`（见 [phase10.1/REPORT.md](phase10.1/REPORT.md)）。
- **发布边界**：根目录 `README.md`、`assets/` 与 `main` 分支均保持未改动；用户验收主页效果并明确授权发布后，再同步最新 `origin/main` 贡献蛇并发布。

## 当前运行架构与素材入口

- **页面入口**：[index.html](index.html)（与 [preview-light.html](preview-light.html) 字节一致）及 [preview-dark.html](preview-dark.html)，由 [build.py](build.py) 基于 `../personal-corner/` 外框模板生成，支持 Play / Pause / Replay / Seek 与 `prefers-reduced-motion`。
- **总控调度**：[story.js](story.js) 维护九幕 `starts[]` 与 `duration = 39.9 s`，在共享 `<canvas id="reading-stage" width="534" height="485">` 与备用 `<svg id="story-art" preserveAspectRatio="xMidYMin slice">` 之间按幕切换：
  - 第 1 幕（`0.00–3.20 s`）：`createReadingShot()`（[reading-shot.js](reading-shot.js)）+ [contour-data.js](reading-motion/redrawn/contour-data.js) + [config.js](reading-motion/lighting/config.js) → 加载 `reading-motion/lighting/` 四张 `1316 × 1195` 原画。
  - 第 2 幕（`3.20–6.40 s`）：`createSecondActV3Shot()`（[second-act-v3/shot.js](second-act-v3/shot.js)）+ [frame-table.js](second-act-v3/frame-table.js) → 加载 [frames-hd.webp](second-act-v3/frames-hd.webp)。
  - 第 3 幕（`6.40–10.30 s`）：`createBuildingShot()`（[building-motion/shot.js](building-motion/shot.js)）+ [atlas.js](building-motion/atlas.js) → 加载 [p0.png](building-motion/p0.png)、[p0-extended.png](building-motion/p0-extended.png)、[patches.png](building-motion/patches.png)。
  - 第 4–9 幕（`10.30–39.90 s`）：切换 SVG `viewBox`，在 [hamster-storyboard-v1.png](../../cpp-humor/storyboards/21-days/hamster-storyboard-v1.png)（第 4、7–9 幕）与 [hamster-aged-panels-v2.png](../../cpp-humor/storyboards/21-days/hamster-aged-panels-v2.png)（第 5–6 幕）双图层间显示。

## 关键资产目录

| 目录 | 职责与定位 | 是否运行时直接依赖 |
| --- | --- | --- |
| `reading-motion/` | 第一幕阅读动作源码、轮廓数据与打光原画（`lighting/`、`redrawn/contour-data.js` 被整页加载；其余为独立试段与对比历史） | 部分依赖（详见 [ASSET_MANIFEST.md](ASSET_MANIFEST.md)） |
| `second-act-v3/` | 第二幕 V3 校白高清运行图集、帧表、播放模块与打包脚本 | 是（`frames-hd.webp`、`frame-table.js`、`shot.js`） |
| `building-motion/` | 第三幕原画 P0、底部延展底图、局部动作图集、播放模块与源 APNG | 是（`p0.png`、`p0-extended.png`、`patches.png`、`atlas.js`、`shot.js`） |
| `assets/` | 2026-11-23 入库的第二幕参考原件 GIF、MP4 候选与来源审计 | 否（原件归档与构建输入） |
| `../../cpp-humor/storyboards/21-days/` | 第 4–9 幕静态分镜源图与完整漫画 SVG | 是（第 4–9 幕 SVG 图层） |
| `phase3.10/`、`phase3.11/`、`phase3.12/`、`phase3.13/` | 各阶段报告、验收对照图、审阅 MP4 与合成脚本 | 否（事实来源：阶段报告与证据） |
| `scratch/` | 第三幕眼部与前爪轻触独立研究源图、提示词与试段 | 否（源素材归档） |
| `writing-motion/`、`style-match/`、`acting/`、`model/` | 第一、二幕早期探索与被替代/否决实验档案 | 否（历史归档） |

## 分支与提交状态

- **工作分支**：`work/profile-development`（不合入 `main`）
  - 画面与代码基线：`fbf691b22f372178edd04a5499fd93556c6c431b`（Phase 3.12，已推送至远端）
  - 文档整理、状态同步与清理提交：`a69038f`（文档与审计）→ `1becee0`（`origin/main` 状态同步）→ Phase 3.13 第一批 + 第二批实际清理收尾
- **线上 `main` 分支（持续自动更新）**：
  - 实测 `origin/main` HEAD：`47daa454c3f470f1da5085d7f517d741e6c88fb2`（`github-actions[bot]`，2026-11-27 11:38:58 UTC，`Update contribution animation`），后续仍由 GitHub Actions 每日自动推进。
  - `main` 的自动更新仅修改 `assets/contributions.svg` 与 `assets/contributions-dark.svg`（较本地旧 `main` 引用 `26aaf82` 已领先 19 个自动提交，此前口头引用 `26aaf82` 已过期）。
  - `work/profile-development` 未改动或合入 `main`；未来正式发布时须基于最新 `origin/main` 同步，避免覆盖贡献蛇自动产物。

## 正式发布 README 与本地动画预览的区别

| 形态 | 路径 | 当前内容与机制 | 发布边界 |
| --- | --- | --- | --- |
| **线上正式主页** | 根目录 `README.md`、`assets/`（`origin/main`） | 现网正在展示的个人主页；`origin/main` 持续由 Actions 自动更新贡献蛇（实测 HEAD `47daa454` 及后续自动提交） | **不以开发试稿替换，确认发布前不合入 `main`** |
| **草稿静态 GIF 发布稿** | [github/README.md](github/README.md) 与 `github/assets/hero-*.gif` | 由 [export.mjs](export.mjs) 在每幕起点后 0.1 s 截取单帧静图拼成 9 帧轮播 GIF，无 JS 依赖 | 仅作便携兼容草稿，**不是**当前连续动作成果 |
| **本地可控制动画预览** | [index.html](index.html) / [preview-light.html](preview-light.html) / [preview-dark.html](preview-dark.html) | HTML + Canvas + SVG 实时播放第 1–3 幕连续动作与第 4–9 幕满幅分镜，支持播放控制与深浅主题 | **当前开发主线与视觉验收入口** |

## 验收口径与边界

- **第二幕原件、素材源与运行图集严格区分**：两份原始 V3 GIF（`second-act-v3-blink-preview.gif` 与 `first-act-plus-second-act-v3-blink-preview.gif`）保持**用户已认可参考原件**状态；Candidate A 1254 px MP4 仅作为高清素材来源，**不扩大为该 MP4 独立验收**；当前实际采用并通过整页视觉验收的是经 Phase 3.12 静态标题底色校白后的无损运行图集 [second-act-v3/frames-hd.webp](second-act-v3/frames-hd.webp)（SHA256 `eb63ca9e948530a489e1e9c1a0652f13c6df2ecd95eb463870ef1af2e581e873`）。
- **验收不自动外推**：前三幕及九幕满幅取景通过视觉验收，不代表后六幕完成或全片授权发布；第 4–9 幕后续新制作的动作均需单独核验与人工验收。
- **便携 GIF 与线上发布边界**：[github/README.md](github/README.md) 及其 `github/assets/hero-*.gif` 仍由 [export.mjs](export.mjs) 按幕截取单帧静图生成，尚未切换为连续动作导出；根目录 `README.md` 与 `main` 未以试稿替换（`origin/main` 仅由 GitHub Actions 自动更新贡献蛇）。

## 阶段报告与归档索引

| 文档 / 目录 | 作用 | 归类 |
| --- | --- | --- |
| [ASSET_MANIFEST.md](ASSET_MANIFEST.md) | 第 1–9 幕运行资产、原始参考原件、SHA256 与验收状态 | 事实来源（素材与验收） |
| [phase3.13/REPORT.md](phase3.13/REPORT.md) | 确立三事实来源、9 目录审计、`main` 状态修正及第一/二批废弃文件清理（已收尾） | 事实来源（阶段报告） |
| [phase3.12/REPORT.md](phase3.12/REPORT.md) | 第三幕纯底部 114 px 完整构图延展与第二幕标题色温对齐（`fbf691b`） | 事实来源（当前采用版本证据） |
| [phase3.11/REPORT.md](phase3.11/REPORT.md) | 九幕纯彩绘满幅取景统一与第二幕高清清晰度诊断（`ec078f8`） | 事实来源（阶段报告） |
| [phase3.10/REPORT.md](phase3.10/REPORT.md) | 恢复第二幕 V3 时序、38 帧查表与 `3.20 / 6.40 s` 切点核验（`ec078f8`） | 事实来源（阶段报告） |
| [scratch/third-act-eye-study/README.md](scratch/third-act-eye-study/README.md) | 第三幕眼部动作独立试段原图与提示词（`4d12226`） | 源素材归档 |
| [scratch/third-act-paw-touch/README.md](scratch/third-act-paw-touch/README.md) | 第三幕前爪轻触独立试段原图与提示词（`4d12226`） | 源素材归档 |
| [NOTES.md](NOTES.md) | 2026-11-01 至 2026-11-03 早期整页与第一、二幕初期探索记录 | 历史归档 |
| [writing-motion/CLEANUP.md](writing-motion/CLEANUP.md) | 第二幕早期书写动作探索与已授权清理清单 | 历史归档 |

## 当前清理进度与下一阶段入口

**Phase 3.13 阶段性清理已正式收尾**：

| 清理事项 | 当前状态 |
| --- | --- |
| Phase 3.13 文档整理、三事实来源确立与提交推送（`a69038f`） | 已完成 |
| 9 个目录、1,998 个历史文件的 A–F 分类与引用审计 | 已完成 |
| `main` 分支真实状态修正（`origin/main` HEAD `47daa454` 及持续自动更新）与一致性复核（`1becee0`） | 已完成 |
| 第一批 + 第二批废弃实验、重复文件与无引用文件清理（删 1,598 文件 / 释 1,602.16 MiB，保留全部已认可素材、反馈/提示词/验收证据与复现脚本） | **已完成** |

现在可正式进入 **第四幕（`Days 698–3648: Learn together.`，`10.30–14.50 s`，时长 4.2 s）** 的静态底图与角色动作制作；进入前后均不改动已通过视觉验收的第一至三幕画面、代码与切点。
