"""七种逻辑门。每次计算都返回新的 Bit，输入保持原值。"""

from core.bit import Bit


def _check_inputs(*inputs: Bit) -> None:
    # 在执行运算符前检查所有输入，防止 Python 将 True 或 1 当作整数运算。
    for signal in inputs:
        if not isinstance(signal, Bit):
            raise TypeError("逻辑门的输入必须是 Bit 对象")


class LogicGate:
    """电路使用具名的门接口，与 Bit 运算符共享同一套 NAND 实现。"""

    @staticmethod
    def nand_gate(a: Bit, b: Bit) -> Bit:
        """与非门。只有两个输入都为 1 时才输出 0。"""
        _check_inputs(a, b)
        return a.nand(b)

    @staticmethod
    def not_gate(a: Bit) -> Bit:
        """非门。将同一信号接到 NAND 的两个输入端。"""
        _check_inputs(a)
        return ~a

    @staticmethod
    def and_gate(a: Bit, b: Bit) -> Bit:
        """与门。将 NAND 的输出取反。"""
        _check_inputs(a, b)
        return a & b

    @staticmethod
    def or_gate(a: Bit, b: Bit) -> Bit:
        """或门。先分别取反，再接入 NAND。"""
        _check_inputs(a, b)
        return a | b

    @staticmethod
    def nor_gate(a: Bit, b: Bit) -> Bit:
        """或非门。只有两个输入都为 0 时才输出 1。"""
        return LogicGate.not_gate(LogicGate.or_gate(a, b))

    @staticmethod
    def xor_gate(a: Bit, b: Bit) -> Bit:
        """异或门。两个输入不同时输出 1。"""
        _check_inputs(a, b)
        return a ^ b

    @staticmethod
    def xnor_gate(a: Bit, b: Bit) -> Bit:
        """同或门。两个输入相同时输出 1。"""
        return LogicGate.not_gate(LogicGate.xor_gate(a, b))
