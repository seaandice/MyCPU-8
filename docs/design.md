# MyCPU-8 设计方法与实验规范

[项目首页](../README.md) · [第 0 章](00-apple-silicon.md) · [组合电路笔记](03-circuits.md)

每次设计一个元件，先问两个问题。**它对外保证什么？如果换掉内部实现，哪些代码应该完全不用改？**

## 一、怎样分模块

**高内聚**指放在一起的功能服务于同一项职责。例如，半加器和全加器都处理二进制加法，初期可以放在同一个 `adders.py`。**低耦合**指一个模块对其他模块的内部细节知道得少。例如，全加器只关心半加器的两个输出，不需要知道异或门用了几个 NAND。

### 建议的依赖方向

箭头读作“使用”。图中已实现比特信号、逻辑门和半加器，其他部分为设计目标。

```mermaid
flowchart TD
    Machine[整机与总线] --> CPU[CPU]
    Machine --> GPU[GPU 绘图]
    Machine --> NPU[神经网络引擎]
    Machine --> Display[显示控制器]
    CPU --> Bus[访存接口]
    GPU --> Bus
    NPU --> Bus
    Display --> Bus
    Bus --> RAM[统一数据 RAM]
    CPU --> ALU[算术逻辑单元]
    CPU --> Reg[时序电路与寄存器]
    ALU --> Add[加法器]
    ALU --> Select[选择器]
    Add --> Gates[逻辑门]
    Select --> Gates
    Gates --> Bit[比特信号]
```

| 边界 | 负责什么 | 不应依赖什么 |
| --- | --- | --- |
| 信号与门 | 表示 0 和 1，计算基本逻辑 | CPU 指令、测试代码 |
| 组合电路 | 由当前输入计算输出 | 历史状态、时钟、终端输出 |
| 时序电路 | 保存状态，在规定时刻更新 | 桌面、调试器 |
| CPU | 按 ISA 执行指令，发出访存请求 | Pygame、串口细节 |
| 整机与设备 | 连接 CPU、共享 RAM、GPU、NPU 和显示器，分派总线请求 | 各元件的私有属性 |
| 测试与调试工具 | 通过公开接口送入数据、观察输出 | 正式模块不得反向导入测试 |

电路的信号可以反馈到寄存器。Python 模块之间仍可保持单向依赖，由整机负责连接。ISA 是硬件和软件共同遵守的行为规范，不等于某一张电路图。

## 二、为什么原来七项测试都通过，模块却接不起来？

早期门测试从练习文件取得 Bit，基础测试从另一个文件取得 Bit。两个类的名字一样，Python 却把它们视为不同类型。两边各自的测试都能通过，连接时输入检查却会抛出 `TypeError`。

现在 [core/bit.py](../core/bit.py) 定义唯一的 Bit。[digital/gates.py](../digital/gates.py) 依赖这个类型。演示入口和测试分别调用这两个模块，正式模块无需导入演示或测试。保留的旧入口也指向这两个模块。

```python
from core.bit import Bit
from digital.gates import LogicGate

a, b = Bit(True), Bit(False)
signal = LogicGate.nand_gate(a, b)
print(signal)                       # 1
print(LogicGate.not_gate(signal))   # 0
print(a, b)                         # 1 0
```

### 怎样验证模块的边界

1. 运行 `python3 -m unittest -v tests.test_integration`。检查新旧导入得到同一个类、一个门的输出可送入另一个门、一个信号可同时接到两个输入端。
2. 运行 `python3 -m unittest discover -v`。用独立手算的真值表验证七种逻辑门，并检查类型错误、输入是否保持原值。
3. 对照 `a.flip()` 与 `~a`。前者修改当前对象，后者产生新对象。一个信号可能同时接到多个门，计算时改写输入会干扰其他门。

逻辑运算的 NAND 组合只维护一份。以 XOR 为例，`LogicGate.xor_gate(a, b)` 检查端口类型后调用 `a ^ b`，而 `Bit.__xor__` 使用四次 `nand` 计算结果。这样基础数据类型不需要反向导入上层模块。

## 三、每一课的设计顺序

| 步骤 | 需要交出的成果 | 半加器示例 |
| --- | --- | --- |
| 1. 规格 | 输入、输出、位宽、非法输入、是否有状态 | 输入两个 Bit，返回两个新的 Bit，顺序为和、进位 |
| 2. 推导 | 真值表或状态转换表 | 手算 00、01、10、11 |
| 3. 结构 | 标出信号名和方向的 Mermaid 电路图 | 两个输入分别接到 XOR 与 AND |
| 4. 验证计划 | 事先写出期望值和边界条件 | 验证和与进位没有颠倒，输入未变，非法类型抛 TypeError |
| 5. 实现 | 使用下层公开接口，自己编写最小实现 | 调用门的公开方法，不访问 Bit._value |
| 6. 集成 | 用真实上游输出驱动下一个模块 | 两个半加器接成全加器，穷举八种组合 |
| 7. 复盘 | 解释正确性与取舍 | 换一种 XOR 实现时，半加器是否需要改动？ |

### 为什么要求独立验证？

如果测试也调用 XOR 来计算期望的和，门电路和测试可能一起出错。可以改用整数算术检查每组输出：

```python
assert int(a) + int(b) == int(sum_bit) + 2 * int(carry_bit)
```

手算 A=B=1。右边只有在 Sum=0、Carry=1 时等于 2。这个等式检查的是数值关系，还要另外检查输出类型、对象独立性和输入是否保持原值。

**以后如何扩展**：小型组合电路穷举输入；寄存器逐拍对照状态；CPU 先跑通一条指令，逐步核对 PC、寄存器和内存；GPU 对照固定命令生成的像素。比较两种设计时同时看结果、门数量、最长信号路径和修改范围。Python 运行时间不能直接代表电路延迟。

## 四、课程与教材依据

| 学习内容 | 原始资料 | 在本项目中的用法 |
| --- | --- | --- |
| 软件接口 | [MIT 6.031 · Specifications](https://web.mit.edu/6.031/www/sp21/classes/06-specifications/) | 明确调用者与实现者各自的责任 |
| 数字电路 | [MIT 6.004 · Synthesis of Combinational Logic](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/e2cc46769d2113149671d12e86c123f1_MIT6_004s09_lec04.pdf) · [Computation Structures 第 7 章](https://computationstructures.org/notes/combinational_logic/notes.html) | 从功能规格和真值表推导电路 |
| 处理器 | [UC Berkeley CS 61C · 数据通路](https://notes.cs61c.org/content/datapath/) · [CPU 实验 Part A](https://cs61c.org/fa26/projects/proj3/part-a/) | 单独验证 ALU 和寄存器组，再接通第一条指令 |
| 体系结构教材 | [CS 61C 教材目录](https://notes.cs61c.org/content/reference/) 中 Patterson 与 Hennessy 的《计算机组成与设计：硬件/软件接口》RISC-V 版第 2 版 | 对照指令集、运算、处理器与存储层次各章 |

课程提供设计与验证方法。项目中的 Python 路径、八位数据宽度、自定义指令集和课时安排属于 MyCPU-8 的教学选择。后续实验应标明参考资料与本项目做出的简化。
