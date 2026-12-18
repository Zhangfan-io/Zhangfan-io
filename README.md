# zhangfan

> Independent developer building open-source tools for **chips / EDA** and **AI-assisted quantitative research**.  
> 芯片 / EDA 工具与 AI 量化研究方向的独立开发者，专注把重复工作做成可靠、可复现的开源工具。

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Verilog" src="https://img.shields.io/badge/Verilog-RTL-0f766e">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="DeepSeek" src="https://img.shields.io/badge/DeepSeek-LLM-4f46e5">
  <img alt="License" src="https://img.shields.io/badge/Open%20Source-MIT-teal">
</p>

## Projects

### Chip / EDA

- **[regtools](https://github.com/Zhangfan-io/regtools)** — Register code generator for chip design: Excel / IR JSON → Verilog RTL (APB / AHB-Lite) + C header + Verilog `.vh` macros + Word handbook.  
  芯片寄存器代码生成器，77+ tests with golden snapshots and GitHub Actions CI.  
  Topics: `verilog` `rtl` `register-generator` `apb` `ahb` `eda` `ic-design`

### Stock / Quant

- **[stock-ai-lab](https://github.com/Zhangfan-io/stock-ai-lab)** — AI stock analysis prompt-backtesting workbench: prompt versioning, batch AI reports (DeepSeek), look-ahead-free market data, forward-adjusted portfolio backtest, prompt scorecard.  
  AI 股票分析提示词回测与筛选系统，388 offline tests and GitHub Actions CI.  
  Topics: `a-share` `stock-analysis` `deepseek` `llm` `prompt-engineering` `backtesting` `quant` `fastapi` `akshare`

## Engineering Practices

- **One focused repository per tool** — each project keeps a standard layout (`src/`, `tests/`, `docs/`, `examples/`), its own Issues, releases and topics.
- **Open source by default** — MIT License; standard attribution in generated artifacts: project name + version + repository link + `Copyright (c) 2026 zhangfan · SPDX-License-Identifier: MIT`.
- **Reproducible & safe** — offline unit tests, CI on every push, and secrets kept in local config files that are never committed.
- **Consistent presentation** — every project follows the shared [README & Visual Standard](README_STANDARD.md) (bilingual mirrored READMEs, one accent color, two font families, unified GIF/diagram style).

## Find My Work

Browse repositories by GitHub topics: [`verilog`](https://github.com/topics/verilog) · [`eda`](https://github.com/topics/eda) · [`stock-analysis`](https://github.com/topics/stock-analysis) · [`deepseek`](https://github.com/topics/deepseek) · [`backtesting`](https://github.com/topics/backtesting)

## Contact

- GitHub: [@Zhangfan-io](https://github.com/Zhangfan-io)
- Issues, PRs and Stars are welcome.

---

<p align="center"><sub>zhangfan · chips · stocks · open source</sub></p>
