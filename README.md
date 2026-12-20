# Pepe School Land 笔刷改编 · 顶点绘制版

[![Blender](https://img.shields.io/badge/Blender-4.5%2B-orange?style=flat-square&logo=blender)](#安装与使用)
[![License](https://img.shields.io/badge/assets-CC%20BY%204.0-blue?style=flat-square)](LICENSE)

> 将 Pepe School Land V3 的笔触风格，改编为 Blender 网格顶点绘制笔刷。

原版是 **Pepe School Land - Brush Pack V3** 的 Grease Pencil 笔刷 preset；本项目将笔刷用途改编到 Blender 网格 **Vertex Paint（顶点绘制）**。笔尖透明 PNG 为本项目独立重绘，并已打包进 `.blend` 资产文件。

**English** — An independent Vertex Paint adaptation inspired by Pepe School Land Brush Pack V3.

## 目录

- [效果预览](#效果预览)
- [项目简介](#项目简介)
- [笔刷内容](#笔刷内容)
- [安装与使用](#安装与使用)
- [常见问题](#常见问题)
- [贡献与致谢](#贡献与致谢)
- [附录](#附录)

## 效果预览

![笔刷笔尖预览](docs/brush-preview.png)

## 项目简介

| | |
|---|---|
| **做什么** | 用纹理遮罩在网格顶点颜色上画出铅笔、炭笔、喷洒、草叶、石纹和云雾等笔触 |
| **适用模式** | Blender Mesh Vertex Paint |
| **Blender 版本** | 4.5 或更高版本 |
| **笔刷数量** | 11 支，包含 Clouds |
| **不适用模式** | Grease Pencil Draw、Texture Paint；这些模式使用不同的笔刷系统 |

## 笔刷内容

- **Graphite / Ink Rough / sCharcoal**：线性、粗糙和颗粒笔触
- **Spray / Spread / tex_wet / Clouds**：喷点、扩散、湿润和云雾
- **tex_grass_1 / tex_leafs_1**：草叶纹理
- **tex_oil_1 / tex_stone_1**：油画肌理和石纹

笔刷颜色可以在 Vertex Paint 工具设置中调整。数位笔压力可控制大小和力度；鼠标通常使用固定压力。

## 安装与使用

1. 下载 `assets/Vertex Paint Stamps.blend`。
2. 放入 Blender 4.5 的 brushes 资产目录：

   ```text
   <Blender 安装目录>/4.5/datafiles/assets/brushes/
   ```

   Steam 安装示例：`D:\SteamLibrary\steamapps\common\Blender\4.5\datafiles\assets\brushes\`
3. 重启 Blender，或在 Asset Browser 刷新 **Essentials** 资产库。
4. 选中网格并进入 **Vertex Paint**，在 **Mesh Vertex Paint** 分类选择笔刷。
5. 选取绘制颜色后在模型表面绘制。顶点颜色细节受网格密度影响；想保留更细的纹理，可先细分模型。

## 常见问题

<details>
<summary>为什么在 Grease Pencil Draw 里看不到？</summary>

本包是网格 Vertex Paint 笔刷，只在 Mesh Vertex Paint 分类出现。Grease Pencil Draw 创建的是 GP 笔画，使用另一套 GP 专用画笔。

</details>

<details>
<summary>为什么鼠标画出来比预览规整？</summary>

鼠标没有数位笔的连续压力输入，笔刷力度和大小变化会更少。Graphite 加了轻微抖动；有压感笔时也会响应压力。

</details>

<details>
<summary>刷痕细节不够明显怎么办？</summary>

Vertex Paint 存储的是网格顶点颜色。低面数网格无法保留很细的笔触，可增加网格密度，并检查材质是否读取顶点颜色。

</details>

## 贡献与致谢

这是独立社区改编项目，并非 Pepe School Land 官方发布。笔刷设计受到 **Pepe School Land - Brush Pack V3** 的启发。感谢作者 **Daniel Martínez Lara（Pepe School Land）** 分享 Grease Pencil 笔刷与示例。原作下载页：[Grease Pencil Brush Pack](https://www.pepe-school-land.com/grease-pencil-brush-pack)；演示视频：[035 Brush Pack For Grease Pencil in Blender 4.4](https://www.youtube.com/watch?v=l4ehMzcOr2w)。

本仓库的透明 PNG 笔尖由本项目独立绘制生成；未包含原作者 `.blend`、原始纹理或截图提取纹理。笔刷名称用于说明笔触类型及兼容原作者的命名习惯，不表示作者参与或背书。

欢迎提交问题和改进建议。提交问题时请附 Blender 版本、绘制模式和复现步骤。

## 附录

- `assets/Vertex Paint Stamps.blend`：可直接装入 Blender 资产库的笔刷包。
- `assets/stamps/`：独立绘制的透明笔尖 PNG。`docs/brush-preview.png`：笔尖纹理预览。
- `tools/make_stamps.py`：生成独立笔尖 PNG 的脚本。
- 资产与脚本采用 [CC BY 4.0](LICENSE)。致谢原作者不替代本项目许可证。








