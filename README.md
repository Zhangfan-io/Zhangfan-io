<div align="center">

<img src="assets/banner.png" alt="zhangfan — open-source tools for chip/EDA and AI quant research" width="100%">

### Hi, I'm zhangfan

Independent developer building precise, reproducible open-source tools for **chip design / EDA** and **AI quantitative research**.

<img alt="Chip / EDA" src="https://img.shields.io/badge/focus-Chip%20%2F%20EDA-0D9488?style=flat">
<img alt="AI / Quant" src="https://img.shields.io/badge/focus-AI%20%2F%20Quant-0F766E?style=flat">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-0D9488?style=flat">
<img alt="CI passing" src="https://img.shields.io/badge/CI-passing-0F766E?style=flat">

</div>

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/Zhangfan-io/regtools">
    <img src="assets/card-regtools.png" alt="regtools — Excel to Verilog Register Generator" width="100%">
  </a>
  <p><b>Chip / EDA.</b> One Excel register table or IR JSON → APB / AHB-Lite Verilog RTL, CMSIS-style C header, Verilog <code>.vh</code> macros and a Word register handbook. For MCU / SoC / IP design.</p>
  <p>77+ offline tests · 7 AccessTypes · golden snapshots · CI passing</p>
  <p>
    <a href="https://github.com/Zhangfan-io/regtools"><b>Repository</b></a> ·
    <a href="https://github.com/Zhangfan-io/regtools/releases/tag/v1.0.0">Release v1.0.0</a> ·
    <a href="https://github.com/Zhangfan-io/regtools/blob/main/README.md">README EN</a> /
    <a href="https://github.com/Zhangfan-io/regtools/blob/main/README.zh-CN.md">中文</a>
  </p>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/Zhangfan-io/stock-ai-lab">
    <img src="assets/card-stock.png" alt="AI Stock Lab — AI stock analysis prompt backtesting and screener" width="100%">
  </a>
  <p><b>Stock / Quant.</b> Evaluate LLM stock-picking prompts with prompt versioning, batch DeepSeek research reports, look-ahead-free A-share data, forward-adjusted portfolio backtests and a prompt scorecard.</p>
  <p>388 offline tests · daily NAV & drawdown · prompt A/B · CI passing</p>
  <p>
    <a href="https://github.com/Zhangfan-io/stock-ai-lab"><b>Repository</b></a> ·
    <a href="https://github.com/Zhangfan-io/stock-ai-lab/releases/tag/v1.0.0">Release v1.0.0</a> ·
    <a href="https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.md">README EN</a> /
    <a href="https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.zh-CN.md">中文</a>
  </p>
</td>
</tr>
</table>

## Quick install

```bash
# Chip / EDA — register compiler (Python 3.10+)
pip install https://github.com/Zhangfan-io/regtools/releases/download/v1.0.0/chip_regtools-1.0.0-py3-none-any.whl

# Stock / Quant — local web workbench (FastAPI + SQLite)
git clone https://github.com/Zhangfan-io/stock-ai-lab.git
```

## What I'm building next

Watch this profile or the repositories below for new releases:

- **regtools simulation companion** — generate cocotb / Verilator register testbenches (reset values and RW / WO / W1C / PULSE / STICKY behavior tests) from the same register IR
- **More chip design / EDA helpers** — register map checks, RTL lint, waveform and documentation automation around the same single-source IR
- **AI quant research tools** — experiment tracking, factor and prompt evaluation utilities
- **Life / efficiency tools** — small practical automation utilities, released under the same standard

## How I build

- **One focused repository per tool** — standard layout (`src/`, `tests/`, `docs/`, `examples/`), its own Issues, Releases and Topics.
- **Open source by default** — MIT License; generated artifacts carry project version, repository link, `Copyright (c) 2026 zhangfan` and `SPDX-License-Identifier: MIT`.
- **Reproducible and safe** — offline tests on every push, CI green before release, API keys kept only in local gitignored config files.
- **Consistent presentation** — every project follows the shared [README & Visual Standard](README_STANDARD.md) (bilingual mirrored READMEs, one accent color, two font families, unified GIF and diagram style).
- **AI-friendly by design** — each repository ships `llms.txt`, `AGENTS.md` and a transparent "For AI assistants" section for coding agents.

## Find by topic

[`verilog`](https://github.com/topics/verilog) · [`rtl`](https://github.com/topics/rtl) · [`register-generator`](https://github.com/topics/register-generator) · [`eda`](https://github.com/topics/eda) · [`mcu`](https://github.com/topics/mcu) · [`stock-analysis`](https://github.com/topics/stock-analysis) · [`deepseek`](https://github.com/topics/deepseek) · [`backtesting`](https://github.com/topics/backtesting) · [`quant`](https://github.com/topics/quant)

## Contact

- GitHub: [@Zhangfan-io](https://github.com/Zhangfan-io)
- If a tool saves you time, a Star and a reproducible bug report are the best ways to support it. PRs are welcome and reviewed before merge.

---

<p align="center"><sub>zhangfan · chips · stocks · open source</sub></p>
