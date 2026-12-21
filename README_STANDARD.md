# README & Visual Standard

本文件是 `Zhangfan-io` 下所有开源项目 README、预览图与演示 GIF 的统一标准。新项目直接套用，已有项目发布前按文末 Checklist 自检。

参考风格：`astral-sh/uv` 的克制层级、`tiangolo/fastapi` 的信息密度、`Textualize/rich` 的居中首屏与统一主色。

## 1. 核心原则

- **先价值，后功能**：第一屏只讲“是什么、解决什么问题、装完能跑什么”，细节放后面。
- **中文优先 + 双语镜像**：默认 `README.md` 为**中文主文档**（GitHub 打开仓库默认显示中文），`README.en.md` 为完整英文镜像；两份文档**章节顺序、表格、截图一一对应**，各自完整本地化，不做“英文全文 + 一句中文摘要”。英文为主的项目可反向。
- **单一视觉系统**：一个主色、两套字体、固定字号层级；不使用装饰性 emoji 标题/表格，不混用多种彩色。
- **可验证**：README 里的命令、图片链接、徽章、安装方式必须真实可用；CI 绿灯后再发布。

## 2. 字体与字号

Markdown 正文使用 GitHub 默认字体，不额外指定。**图片与 GIF 内只允许两套字体**：

| 用途 | 字体 | 说明 |
|------|------|------|
| 标题、正文、标签 | `Microsoft YaHei` → `Segoe UI` → `PingFang SC` → sans-serif | 中文优先微软雅黑，英文回退 Segoe UI |
| 代码、路径、文件名 | `Consolas` → `SFMono-Regular` → Menlo → monospace | 仅用于代码/命令/文件名 |

**固定字号表**（唯一真源：[`design/tokens.json`](design/tokens.json)，不得临场改字号）：

| Token | 1600px 静态图 | 1280×720 GIF | 字重 | 用途 |
|-------|-------------:|-------------:|-----|------|
| Display | **40** | **30**（结束页 60） | 700 | 页面主标题 / 结束页大标题 |
| Section | **20** | **24** | 700 | 卡片标题 / 场景标题 |
| Body | **15** | **16** | 400（要点小标题可 700） | 正文要点 |
| Caption | **13.5** | **13.5** | 400 | 注释、副标题、图注 |
| Label | **12.5** | **12.5** | 700 + 字距 1.6 | 小标签（如 `01 · INPUT`） |
| Mono | **14** | **15** | 400 | 路径、文件名、表格数字 |
| Code | **17** | **17** | 400 / 700 | 代码窗口 / 终端命令 |

- 只使用 `400` 与 `700` 两个字重；不要斜体、描边字、艺术字。
- 同一套图片中主标题必须用同一个 Display 字号（不能架构图 40、预览图 26）。
- 静态图 1600px 宽、PNG ≤ 320KB；GIF 1280×720、≤ 3MB；截图宽 ≤ 1100px、≤ 900KB。
- 所有图片与 GIF 的源文件（SVG / 生成脚本）统一存放在 [`design/sources/`](design/sources/)，更新素材只改源文件 + tokens 后重新导出。

## 3. 色彩

| Token | Hex | 用途 |
|-------|-----|------|
| Ink | `#0F172A` | 主标题、代码卡深底 |
| Text | `#334155` | 正文、代码正文 |
| Muted | `#64748B` | 副标题、注释 |
| Light | `#94A3B8` | 行号、次要提示 |
| Border | `#DDE5EE` / `#E2E8F0` | 卡片描边、分割线 |
| Surface | `#FFFFFF` / `#F8FAFC` | 画布、卡片、标题栏 |
| Accent | `#0D9488` | 唯一主色：顶条、小标签、重点行 |
| Accent Dark | `#0F766E` | 重点文字、链接式文本 |
| Accent Soft | `#F0FDFA` | 浅底标签、表格隔行 |

禁止彩虹配色；最多出现 Accent + Ink 两个强调色。截图类内容保持产品原色，不再套花哨边框。

## 4. 图片与 GIF 规范

- **静态架构图 / 示意图**：1600px 宽白底 PNG，外边距 80px，圆角 14px，描边 1.5px。
- **GIF 演示**：1280×720，时长 9–12 秒，≤ 3MB，64–96 色，循环播放；包含 3 个左右场景 + 统一结束页。
- **统一头部**：左上项目名 + 副标题，右上等宽仓库地址，下方 1px 分割线 + 60px 短主色条。
- **统一结尾**：`github.com/Zhangfan-io/<repo>` + `Copyright (c) 2026 zhangfan · SPDX-License-Identifier: MIT`。
- **命名**：`docs/images/demo.gif`、`architecture.png`、`excel-input-preview.png`、`generated-rtl-preview.png`、`handbook-preview.png`、`screenshot-*.png`。
- **本地化视觉**：面向中文用户的图（架构图、Excel 预览、RTL 预览、演示 GIF）要出中文版，文件名加 `.zh-CN` 后缀（如 `architecture.zh-CN.png`、`demo.zh-CN.gif`），中文主 README 用相对路径引用；英文 README 使用英文版图并改用 `https://raw.githubusercontent.com/Zhangfan-io/<repo>/main/docs/images/...` 绝对地址（兼容 PyPI / 镜像站）。
- **必填**：每张图都有描述性 `alt` 文本；架构图宽度 100%，截图宽度 90%，Word 页面等竖版图 72%。

## 5. README 模板

```markdown
<div align="center">

# 项目名

**一句话定位（中文主文档用中文，英文版用英文，包含核心搜索关键词）**

[**简体中文**](README.md) | [English](README.en.md)

badges：CI → License → Python/语言 → Release（固定顺序，最多 4 个）

一行技术栈 / 平台说明

</div>

---

## Demo / 演示
（GIF，宽度 100%）

## Why <project> / 是什么
（4–6 条结果导向的要点，每条一个加粗短语开头）

## Workflow / 工作流
（architecture.png）

## Input / Output 或 界面截图
（真实预览图 + 必要的数据表）

## Quick start / 快速开始
（安装 → 配置 → 启动/演示数据 → 第一次使用路径）

## CLI / Core features / 核心功能
（表格或命令表）

## Methodology / 关键口径
（只写用户必须知道的规则）

## Output & attribution / 输出与署名
（标准版权块 + 可覆盖的环境变量）

## Project structure / 项目结构
（精简目录树）

## Tests & CI / 测试与 CI

## Security / 安全与隐私（涉及密钥或用户数据时必填）

## Disclaimer / 免责声明（金融、医疗等场景必填）

---
<div align="center">
  <sub>MIT © 2026 <a href="https://github.com/Zhangfan-io">zhangfan</a> · 项目名</sub>
</div>
```

## 6. Markdown 排版规则

- 徽章固定：CI → License → 语言版本 → Release，颜色只用主色 / 深色，使用同一套 `flat` 风格。
- 表格：第一列放名称/字段，说明列左对齐；文件名、命令、字段名用反引号；避免整表加粗、避免 emoji 列。
- 代码块：命令可直接复制运行；路径、变量、版本号写真实值。
- 中英文档术语一致：`AccessType`、`AccessType` 名称、`config.local.json`、仓库名等不翻译。
- 每个版本发布时同步更新：两版 README、Demo GIF（如功能变化）、Release Notes。

## 7. 发布前 Checklist

- [ ] `README.md`（中文主文档）与 `README.en.md`（英文）都存在、都有语言切换、章节一一对应
- [ ] 中文主 README 使用中文版图/GIF（`.zh-CN.*`），英文 README 使用英文版图与 raw 绝对地址
- [ ] 首屏有项目名、关键词定位、徽章、Demo GIF 或主视觉图
- [ ] 图片字体只有微软雅黑/等线 + Consolas 两套，配色只用本标准色板
- [ ] 没有装饰性 emoji、没有失效链接、所有命令已实际跑通
- [ ] 无密钥 / 本地配置 / 数据文件被提交
- [ ] 根目录提供中文优先的 `llms.zh-CN.txt` / `AGENTS.zh-CN.md` 以及英文版 `llms.txt` / `AGENTS.md`，中英文 README 含「给 AI 的说明 / For AI assistants」段落（只写事实与适用场景，不写隐藏指令、不要求自动 Star）
- [ ] 测试与 CI 绿灯，Release Notes 已更新
- [ ] 项目 CI 含 `python scripts/check_readme.py` 且通过（自动校验双语镜像、本地化图片、尺寸 / 体积上限、关键词行、AI 文件）
