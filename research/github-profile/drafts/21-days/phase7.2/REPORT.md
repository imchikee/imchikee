# Phase 7.2 · Act 7「Reverse aging.」

两张放瓶姿势继续保留深灰毛。瓶子落稳后，仓鼠保持同一笑眼姿势 42 帧（1.400 秒），胸腹三簇灰毛和两侧三簇飘毛依次变浅、变细，最终褪净。接着睁眼、短暂笑眯眼，再以年轻睁眼姿势结束。APNG 循环时从末帧直接切回首帧原画，MP4 单次播放停在年轻姿势。

## 时间线

| 帧（含首尾） | 时间 | 姿势 |
|---|---:|---|
| 000–009 | 0.00 s | `original`，P0 |
| 010–013 | 0.33 s | `Y_gulp_in` |
| 014–029 | 0.47 s | `Y_gulp` |
| 030–033 | 1.00 s | `Y_gulp_in` |
| 034–038 | 1.13 s | `Y_lower_in_grey` |
| 039–043 | 1.30 s | `Y_lower_out_grey` |
| 044–054 | 1.47 s | `Y_fade_1`，深灰毛簇 |
| 055–065 | 1.83 s | `Y_fade_2`，浅银灰细毛与暖金星点 |
| 066–076 | 2.20 s | `Y_fade_3`，淡灰余丝 |
| 077–085 | 2.57 s | `Y_young_joy`，褪净、闭眼 |
| 086–113 | 2.87 s | `Y_young`，年轻睁眼 |
| 114–123 | 3.80 s | `Y_young_joy`，短暂笑眼 |
| 124–137 | 4.13 s | `Y_young`，年轻睁眼收尾 |

## 源图与配准

`source/Y_gulp_in.png`、`source/Y_gulp.png`、`source/Y_young.png` 和 `source/Y_young_joy.png` 逐字节复制自 Phase 7.1。P0 来自 `hamster-storyboard-v1.png` 的 `[20, 827, 406, 1199]` 裁切，原生尺寸 386 × 372。五张新源图由内置 ImageGen 按 `precise-object-edit` 生成，每次输入为 1544 × 1488。生成结果原样存入 `source/`。

`build.py` 沿用 Phase 7.1 的配准，使用标题、架上植物、两条书脊、瓶盖和笔记本的静态边缘，在 ±3% 缩放与 ±8 像素平移内搜索。两张放瓶图以 Phase 7.1 的对应关键帧为底板，局部替换胸腹与飘毛。三张褪灰图都以合成后的 `Y_young_joy` 为同一底板，只在胸腹开阔绒毛与三处飘毛多边形内换用新彩绘，羽化位于多边形内侧。显示帧按 `xMidYMin slice` 输出 534 × 485，胸腹编辑范围止于原生 y=339。

## 验证与复现

九张源图的配准均为 `(0%, 0, 0)`。输入放大到 1544 × 1488，ImageGen 返回 1278 × 1231 原件，构建时以 Lanczos 还原到原生尺寸。新图与编辑参考如下。

| `source/` 文件 | 第一张输入 | 第二张输入 | 采用的 ImageGen 原件 |
|---|---|---|---|
| `Y_lower_in_grey.png` | `phase7.1/keyframes/044-Y_lower_in.png` | P0 | `exec-b492f5f8-98fb-4546-96ad-aa5cf4f92750.png` |
| `Y_lower_out_grey.png` | `phase7.1/keyframes/047-Y_lower_out.png` | P0 | `exec-bb32b1b0-e7cd-4a77-b2b2-d09a49b0a838.png` |
| `Y_fade_1.png` | `phase7.1/keyframes/074-Y_young_joy.png` | P0 | `exec-af140f7f-cf16-4b4d-b12c-b8a2fa39616b.png` |
| `Y_fade_2.png` | `Y_fade_1.png` | `phase7.1/keyframes/074-Y_young_joy.png` | `exec-318c2b55-9e5d-4302-9b86-fbef2d7548ac.png` |
| `Y_fade_3.png` | `Y_fade_2.png` | `phase7.1/keyframes/074-Y_young_joy.png` | `exec-5f62575b-7fef-4963-ad8c-b97fe3ec2428.png` |

以下是原生合成图相对 `Y_young_joy` 的平均 RGB 绝对差（0–255），三个通道等权。第三段的初稿使飘毛处的纸底偏亮，复绘时以年轻帧的墙面色值为准。

| 区域 | ① 深灰 | ② 浅银灰 | ③ 残丝 | 年轻笑眼 |
|---|---:|---:|---:|---:|
| 胸腹 `FADE_BELLY` | 28.945 | 13.117 | 8.373 | 0 |
| 飘毛 `MAGIC` | 24.311 | 21.174 | 12.085 | 0 |

- 原生帧和显示帧的褪灰遮罩外均为 0 像素差。首帧等于渲染后的 P0，末帧等于 `Y_young`。APNG 解码后 138 帧逐像素匹配渲染，每帧 1/30 秒，`loop=0`。FFprobe 确认 MP4 为 H.264 `yuv444p`，534 × 485，30 fps，138 帧，4.600 秒，`moov` 在 `mdat` 前。
- 已逐张查看两个放瓶帧、三段褪灰、干净笑眼及 11 格 `key-moments.jpg`。深灰毛簇在两次放瓶期间都保持清晰，随后可读为深灰、银灰细毛、淡灰余丝、褪净四步。目视未见双瓶、帽耳重影、胸腹接缝或眼白。放瓶进入锁定笑眼时，手绘毛簇轮廓有轻微换帧。
- Chrome 158.0.8127.36 在 534 × 485、DPR 1 连续播放 10.803 秒。164 张截图逐帧匹配 APNG 中的姿势，捕捉到两轮完整顺序，静态区域漂移为 0 像素。

在本目录运行 `python3 build.py`，需要 Pillow 和带 APNG、libx264 编码器的 FFmpeg。

<details>
<summary>五张新图的最终提示词</summary>

每次将对应的共用提示和单图指令合并发送。

**放瓶两帧与第一段褪灰的共用提示**

```text
Use case: precise-object-edit. Edit IMAGE 1 only, a full 1544 × 1488 colored-pencil and warm watercolor Act 7 animation cel. Return one full image with identical framing, no border. IMAGE 2 is the original P0 dark gray pencil fur reference only. Pixel-lock image 1's title, walls, books, glassware, desk, paper grain, lighting, hamster pose and proportions, green cap, ears, closed crescent eyes ^^, nose, cheeks, smile, both paws and exact single blue flask. Paint ONLY the grey pencil tufts on open cream chest and belly and in the nearby air, keeping the warm color-pencil grain. Follow P0's tapered bundles of individual charcoal gray pencil hairs, no diffuse smudges. Keep all shapes feather-tipped naturally into the cream-colored hairs. Coordinates below refer to the 386 × 372 native panel, multiply by four for the supplied image. Air tufts are above the books centered around (44,175), right near (364,201), and small right near (329,239), staying within 16,150 to 67,201, 343,176 to 385,221, and 316,227 to 343,247, respectively.
```

**Y_lower_in_grey**

```text
Restore three near-full dark grey tufts in the exact existing chest and belly tuft locations to 90–95% of P0 strength. Enlarge and darken the existing wisps to equal P0 shapes, with chest center near (149,247), larger lower-left near (149,303), and lower-right near (204,301), well above y=345. Restore the three floating aged tufts to strong dark grey in the same P0 positions. The flask is still mid-lowering and the grey must read as strong and bold.
```

**Y_lower_out_grey**

```text
Restore three prominent dark grey tufts to 85–90% of P0 strength. Paint two definite P0-sized lower tufts near (158,306) and (211,302), fully above y=345, and a chest tuft beside/below the lowered flask base in x=177–233, y=231–271, keeping clear of both paws and glass. All three floating tufts should be crisp at 85–90% of P0. The flask is approaching settled and the grey still reads as strong.
```

**Y_fade_1**

```text
Stage 1, strongly aged, about 85% of P0 darkness and density. Draw three clearly separated broad P0-sized dark gray furry patches of individual angled pencil strokes: a chest tuft from x=185–240, y=231–271 clearly to the lower right of the settled flask, a lower belly tuft from x=134–173, y=274–326, and a lower-right tuft from x=187–228, y=283–320. Keep the tufts and all strokes on open cream fur. Restore all three dark grey floating tufts, matching P0 placement and pencil texture, and put just the earliest tiny warm-golden pencil glints at tuft edges. This must look unmistakably aged at 534 × 485.
```

**第二、第三段褪灰的共用提示**

```text
Use case: precise-object-edit. Edit IMAGE 1 (the previous stage, 1544 × 1488 fixed crop); IMAGE 2 is the final clean youthful reference for just the color and base texture of the fur. Return one full panel in the same crop, no border. Match the original warm colored-pencil and watercolor on paper. Preserve the exact poses, head, cap, ears, black closed-crescent smile eyes ^^, brows, cheeks, mouth, paws, position and shape of the single lowered blue flask and every detail of shelves, books, glassware, desk and title. Directly edit just the existing three grey belly tufts and three grey floating tufts; each tuft must stay centered exactly where it already is. The fur should keep the same direction and tapered pencil lines. Maintain the original underlying cream fur and golden paper texture in the edited areas. All remaining gray hairs should be gray, distinct from the warm cream. Draw sparse small warm golden pencil sparkles directly around those tufts, no neon or digital bloom.
```

**Y_fade_2**

```text
Stage 2: thin and break up those six grey tufts into shorter, visibly paler silver-gray pencil strokes. Reduce the combined contrast, density and area of the charcoal marks to 45–50% of Image 1's full early-stage effect. Keep the three body and three air tufts separately readable at 534 × 485; roughly half the previous strokes should survive, in much lighter silver gray with more cream texture between them. Tiny warm golden pencil glints gently brighten around the dissolving tips, no extra objects.
```

**Y_fade_3**

```text
undefined
```

</details>
