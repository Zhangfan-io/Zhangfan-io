# 张凡 (zhangfan)

芯片设计与验证方向开发者，平时写 RTL、寄存器、总线协议和仿真环境，也做一些 AI 量化与效率工具。习惯先把重复的工程工作做成自己顺手的小工具，再整理开源。

## 目前开源的项目

- [regtools](https://github.com/Zhangfan-io/regtools)：芯片寄存器代码生成器，把 Excel / IR JSON 生成 APB / AHB-Lite RTL、C 头文件、.vh 宏和 Word 手册。77 个测试，CI 通过，MIT 许可。文档：[中文](https://github.com/Zhangfan-io/regtools/blob/main/README.md) / [English](https://github.com/Zhangfan-io/regtools/blob/main/README.en.md)
- [AI Stock Lab](https://github.com/Zhangfan-io/stock-ai-lab)：用回测检验 AI 选股提示词的本地 Web 工作台，支持 DeepSeek 批量研报、无未来信息 A 股数据和前复权组合回测。388 个测试，CI 通过，MIT 许可。文档：[中文](https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.md) / [English](https://github.com/Zhangfan-io/stock-ai-lab/blob/main/README.en.md)

## 其他在做和整理中的方向

手头还有一批项目，会按统一规范陆续开源：

- 芯片 RTL 与 IP：CPU、总线协议、DMA、SRAM、时钟与复位、CORDIC 等
- 验证与仿真：仿真环境、形式验证、测试计划与调试脚本
- EDA 工具：寄存器工具、RTL 生成、文档与流程辅助
- AI 与量化：回测、提示词评估、选股数据工具
- 生活与效率小工具

## 最近

- 给 regtools 增加 cocotb / Verilator 寄存器测试生成
- 继续整理其他芯片设计辅助工具

## 联系

- GitHub：[@Zhangfan-io](https://github.com/Zhangfan-io)
- 有问题直接开 Issue，欢迎提 PR，合并前会先 review。
