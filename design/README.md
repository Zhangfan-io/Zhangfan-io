# Design & Asset Kit

本目录是 `Zhangfan-io` 所有开源项目视觉素材的**单一数据源**。

- [`tokens.json`](tokens.json) — 字号、字体、颜色、画布与文件大小上限的机器可读定义
- [`README_WRITING_PROMPT.md`](README_WRITING_PROMPT.md) — 给 AI 用的 README / 个人主页写作提示词（语气、加粗/代码框/表格限制、自检清单）
- `sources/` — 架构图 SVG 源文件、演示 GIF 生成脚本、README 审计脚本（中英文各一套）

## 固定字号（像素）

| Token | 1600px 静态图 | 1280×720 GIF | 用途 |
|-------|-------------:|-------------:|------|
| Display | 40 | 30（结束页 60） | 页面主标题 |
| Section | 20 | 24 | 卡片 / 场景标题 |
| Body | 15 | 16 | 正文要点 |
| Caption | 13.5 | 13.5 | 注释、副标题 |
| Label | 12.5 | 12.5 | 英文小标签（字距 1.6） |
| Mono | 14 | 15 | 路径、文件名、表格数字 |
| Code | 17 | 17 | 代码窗口 / 终端命令 |

只使用 `400` 与 `700` 两个字重；图片里只有两套字体：`Microsoft YaHei → Segoe UI` 与 `Consolas`。

## 颜色

主色 `#0D9488`，深主色 `#0F766E`，浅底 `#F0FDFA`；文字 `#0F172A / #334155 / #64748B / #94A3B8`；边框 `#DDE5EE / #E2E8F0`；表面 `#FFFFFF / #F8FAFC`。

## 更新流程

1. 修改 `tokens.json` 或 `sources/` 下对应的 SVG / 脚本
2. 用 Inkscape 导出 1600px PNG（架构图、Excel 预览、RTL 预览）或运行 GIF 脚本生成 1280×720 GIF
3. 复制到项目 `docs/images/`（中文文件后缀 `.zh-CN`）
4. 项目 CI 中的 `scripts/check_readme.py` 会自动检查 README 结构、图片尺寸 / 大小、双语镜像与 AI 文件是否齐全

## 当前源文件

| 文件 | 输出 |
|------|------|
| `sources/rfgen_arch_en.svg` / `rfgen_arch_zh.svg` | `regtools/docs/images/architecture.png` / `architecture.zh-CN.png` |
| `sources/rfgen_excel_en.svg` / `rfgen_excel_zh.svg` | `regtools/docs/images/excel-input-preview.png` / `.zh-CN.png` |
| `sources/rfgen_rtl_en.svg` / `rfgen_rtl_zh.svg` | `regtools/docs/images/generated-rtl-preview.png` / `.zh-CN.png` |
| `sources/stock_arch_en.svg` / `stock_arch_zh.svg` | `stock-ai-lab/docs/images/architecture.png` / `.zh-CN.png` |
| `sources/make_regtools_gif_en.py` / `_zh.py` | `regtools/docs/images/demo.gif` / `demo.zh-CN.gif` |
| `sources/make_stock_gif_en.py` / `_zh.py` | `stock-ai-lab/docs/images/demo.gif` / `demo.zh-CN.gif` |
