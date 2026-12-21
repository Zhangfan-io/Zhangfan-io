# README & 视觉标准

本文件是 `Zhangfan-io` 下所有开源项目 README、预览图、GIF 与个人主页的统一标准。写作提示词见 [`design/README_WRITING_PROMPT.md`](design/README_WRITING_PROMPT.md)，机器可读的视觉参数见 [`design/tokens.json`](design/tokens.json)。

## 1. 原则

- 中文主文档：默认 `README.md` 是中文，`README.en.md` 是完整英文镜像；两份文档的章节、图片与表格一一对应。
- 平实语气：像工程师向同事说明项目，先写能做什么，再写怎么用；禁止营销词、AI 腔、口号、排比句和拉票话术。
- 少即是多：正文里少加粗、少行内代码、少表格、少图片；信息靠结构清楚，不靠装饰。
- 可验证：命令、图片、徽章、安装方式必须真实可用，CI 通过后再发布。

## 2. 排版硬规则（由 CI 检查）

- 全文加粗不超过 3 处，只用于真正的警告。表格内禁止加粗。
- 表格单元格内禁止行内代码（反引号）。列名、字段名、文件名直接写普通文本。
- 全文表格不超过 2 个，列数尽量不超过 3 列；能用短列表说清就不做表格。
- 行内代码只用于需要原样输入的命令、路径或标识符；一段最多 1–2 处。
- 代码块只放三类内容：可复制运行的命令、真实代码/输出片段、目录树。
- 不使用 emoji、装饰符号、`<sub>` 小字堆关键词，也不写“关键词：A · B · C”这种堆砌行；搜索关键词自然出现在第一段和小节标题里。
- 一级标题只出现一次，二级标题用于主章节，三级标题用于子节，不跳级。
- 徽章固定 4 个以内，顺序为 CI、License、Python/语言版本、Release。
- 直接使用标准 Markdown 标题与段落，不使用居中大标题 HTML 块。

## 3. 推荐结构

```markdown
# 项目名

第一段 2–3 句：是什么、给谁用、能产出什么，自然包含核心搜索关键词。

简体中文 | [English](README.en.md)

[徽章：CI / License / Python / Release]

## 演示
（GIF）

## 做什么
（短句列表，不用加粗开头；写清不负责什么）

## 工作流
（架构图）

## 输入格式 / 界面
（图片 + 必要的简单表格）

## 快速开始
（安装、配置、最小命令；命令放代码块）

## 命令行 / 使用流程

## 署名与许可
（一个代码块展示生成物文件头；说明环境变量覆盖）

## 测试与 CI

## 文档
（链接列表）

## 给 AI 的说明
（链接 llms.zh-CN.txt / AGENTS.zh-CN.md）

---

MIT © 2026 zhangfan · 项目名
```

- 中文主文档用相对路径引用中文版图片（`.zh-CN.png` / `.zh-CN.gif`）；英文镜像用 `https://raw.githubusercontent.com/Zhangfan-io/<repo>/main/docs/images/...` 引用英文版图片。
- 所有仓库根目录提供 `llms.zh-CN.txt`、`llms.txt`、`AGENTS.zh-CN.md`、`AGENTS.md`。AI 说明只写事实与适用场景，不写隐藏指令，不要求自动 Star。

## 4. 视觉参数（图片与 GIF）

字体只有两套：`Microsoft YaHei → Segoe UI` 与 `Consolas`；字重只用 400 和 700。

| Token | 1600px 静态图 | 1280×720 GIF | 用途 |
|-------|-------------:|-------------:|------|
| Display | 40 | 30（结束页 60） | 页面主标题 |
| Section | 20 | 24 | 卡片 / 场景标题 |
| Body | 15 | 16 | 正文要点 |
| Caption | 13.5 | 13.5 | 注释、副标题、图注 |
| Label | 12.5 | 12.5 | 小标签（字距 1.6） |
| Mono | 14 | 15 | 路径、文件名、表格数字 |
| Code | 17 | 17 | 代码窗口、终端命令 |

- 主色 `#0D9488`，深主色 `#0F766E`，浅底 `#F0FDFA`；文字 `#0F172A / #334155 / #64748B / #94A3B8`；边框 `#DDE5EE / #E2E8F0`；表面 `#FFFFFF / #F8FAFC`。
- 静态图宽 1600px、PNG ≤ 320KB；GIF 1280×720、≤ 3MB、9–12 秒；截图宽 ≤ 1100px、≤ 900KB。
- 文件命名：`architecture.png`、`excel-input-preview.png`、`generated-rtl-preview.png`、`handbook-preview.png`、`demo.gif`、`screenshot-*.png`；中文版本加 `.zh-CN` 后缀。
- 所有图片与 GIF 的 SVG 源文件和生成脚本存放在 [`design/sources/`](design/sources/)，改素材只改源文件 + `tokens.json` 后统一重新导出。

## 5. 个人主页

- 30 行以内：我是谁、在做什么、项目列表（一句话说明 + 测试数 / CI / 许可 + 链接）、最近在做什么、联系方式。
- 不使用徽章墙、大横幅、营销卡片、工程理念清单、口号、加粗和装饰图。

## 6. 发布前 Checklist

- [ ] `README.md`（中文主文档）与 `README.en.md`（英文镜像）都存在、有语言切换、二级标题数量一致
- [ ] 全文加粗 ≤ 3 处；表格内没有加粗、没有反引号；表格 ≤ 2 个；没有 emoji 和关键词堆砌行
- [ ] 代码块只包含命令、代码或目录树；所有命令已实际跑通
- [ ] 中文 README 引用中文版图片 / GIF；英文 README 引用英文版图片与 raw 绝对地址
- [ ] 图片尺寸、体积和字体符合 `design/tokens.json`
- [ ] 根目录包含 `llms.zh-CN.txt`、`llms.txt`、`AGENTS.zh-CN.md`、`AGENTS.md`
- [ ] 无密钥、本地配置或数据文件被提交
- [ ] `python scripts/check_readme.py` 通过，测试与 CI 绿灯，Release Notes 已更新
