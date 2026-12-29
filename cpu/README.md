# 处理器 · 目录规划

计划将运算、控制、寄存器组和指令执行分别放在 `alu.py`、`control_unit.py`、`register_file.py` 和 `processor.py`。目前只保留早期练习的兼容入口。新代码使用 `core.bit` 和 `digital.gates`。

[返回项目首页](../README.md)

先按[自定义 MyISA-8 指令表](../isa/README.md)验证 8 位核。未来的 RV32I 实验核单独实现，两个核心通过适配层使用相同的设备接口。参见[数据通路图](../docs/05-system-plan.md)。
