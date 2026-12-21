# zhangfan

专注**芯片设计 / EDA** 与 **AI 量化研究**方向的开源工具开发者。  
喜欢把重复的工程工作做成可复现、可测试、文档清楚的小工具。主要面向中文开发者，同时提供完整英文文档。

<img alt="Chip / EDA" src="https://img.shields.io/badge/focus-Chip%20%2F%20EDA-0D9488?style=flat">
<img alt="AI / Quant" src="https://img.shields.io/badge/focus-AI%20%2F%20Quant-0F766E?style=flat">

## 项目

- **[regtools](https://github.com/Zhangfan-io/regtools)** — 芯片寄存器代码生成器：一份 Excel / IR JSON，生成 Verilog RTL（APB / AHB-Lite）、C 头文件、Verilog `.vh` 宏与 Word 寄存器手册，面向 MCU / SoC / IP 设计。  
  77+ 测试 · CI 通过 · MIT · [中文文档](https://github.com/Zhangfan-io/regtools/blob/main/README.md) / [English](https://github.com/Zhangfan-io/regtools/blob/main/README.en.md)

- **[AI Stock Lab](https://github.com/Zhangfan-io/stock-ai-lab)** — AI 股票分析提示词回测与选股系统：提示词版本管理、DeepSeek 批量研报、无未来信息 A 股行情、前复权组合回测与提示词成绩单。  
  388 测试 · CI 通过 · MIT · [中文文档](https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.md) / [English](https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.en.md)

## 方向

- **芯片 / EDA**：寄存器表编译、RTL 生成、验证与测试平台自动化，打通规格、RTL、固件头文件与文档。
- **AI / 量化**：提示词评估、无未来信息数据处理，以及面向 LLM 研究流程的回测基础设施。
- **下一步**：regtools 的 cocotb / Verilator 寄存器测试生成，以及更多芯片设计辅助工具。

## 工程习惯

- 一个工具一个独立仓库，MIT 许可，各有自己的 Issues、Releases 与 Topics。
- 离线测试 + GitHub Actions CI；生成物带标准署名（`Copyright (c) 2026 zhangfan · SPDX-License-Identifier: MIT`）。
- 中文主文档 + English mirror，统一遵循 [README 与视觉规范](README_STANDARD.md)。
- 仓库内置 `llms.zh-CN.txt` / `llms.txt`、`AGENTS.zh-CN.md` / `AGENTS.md`，方便 AI 工具正确理解和使用。

## 联系

GitHub：[@Zhangfan-io](https://github.com/Zhangfan-io) · 欢迎 Issue、PR 和 Star。
