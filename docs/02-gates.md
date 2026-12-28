# 02 · 从 NAND 搭出七种逻辑门

[上一章](01-bit.md) · [源码](../digital/gates.py) · [测试](../tests/test_gates.py) · [练习原稿](learning/逻辑门练习原稿.md) · [下一章](03-circuits.md)

逻辑门接收信号，计算后返回新的 Bit。原信号还要送到其他门，所以不能在计算时直接翻转输入对象。理想组合门不保存上一次的结果，用静态方法就能表达。

## 先预测，再运行

| A | B | NAND | NOT(A) | AND | OR | NOR | XOR | XNOR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |

- NAND 先求与再取反。把 A 同时接到两端，得到 NOT(A)。
- AND 把 NAND 输出再取反。OR 依据德摩根定律，先把两个输入分别取反，再送入 NAND。
- NOR 对 OR 取反，仅在两个输入都为 0 时输出 1。
- XOR 检测不同，XNOR 对 XOR 取反，用于检测相等。

## 拆开 XOR 看中间信号

从 `LogicGate.xor_gate(a, b)` 开始读。它检查输入后执行 `a ^ b`，Python 随即调用 [Bit.__xor__](../core/bit.py)。下面四个 NAND 就在这个方法里，变量名与图中一致。

```mermaid
flowchart LR
    A((A)) --> N["NAND ① · not_both"]
    B((B)) --> N
    A --> L["NAND ② · left"]
    N --> L
    B --> R["NAND ③ · right"]
    N --> R
    L --> Y["NAND ④ · XOR"]
    R --> Y
```

把 A=1、B=0 代入。第一个门得到 1，两条支路分别得到 0 和 1，最后输出 1。再把 B 改成 1，看看为什么最后输出 0。

## 调试记录

在项目根目录执行以下命令。

```bash
python3 main.py gates
python3 -m unittest -v tests.test_gates
```

| 现象 | 排查方法 |
| --- | --- |
| ModuleNotFoundError | 回到含 `main.py` 的目录，使用 `from core.bit import Bit` 和 `from digital.gates import LogicGate` |
| AttributeError 提示没有 nand | 实例写法为 `a.nand(b)`，静态方法写法为 `LogicGate.nand_gate(a, b)` |
| a & b 报类型错误 | 检查 a 和 b 是否都是 Bit，例如用 `Bit(True)` 表示高电平 |
| 导入时出现多余输出 | 把直接运行的演示放在 `if __name__ == "__main__":` 下面 |

**复习题**　哪一行输入能区分 OR 与 XOR？答案是 11。OR 仍为 1，XOR 为 0。这个区别决定了二进制加法的个位应该用 XOR。
