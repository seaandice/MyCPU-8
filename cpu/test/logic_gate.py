"""以 NAND 为基础实现七种逻辑门，直接运行可查看真值表。"""

# 兼容从项目根目录导入和直接运行本文件两种方式。
if __package__:
    from .test_clase_bit2 import Bit
else:
    from test_clase_bit2 import Bit


class LogicGate:
    @staticmethod
    def nand_gate(a: Bit, b: Bit) -> Bit:
        """与非门：只有两个输入都为 1 时，输出才为 0。"""
        if not isinstance(a, Bit) or not isinstance(b, Bit):
            raise TypeError("逻辑门的两个输入都必须是 Bit 对象")

        # 先求与，再取反。把结果放进新 Bit，保留两个输入的原值。
        and_result = a.read() and b.read()
        nand_result = not and_result
        return Bit(nand_result)

    @staticmethod
    def not_gate(a: Bit) -> Bit:
        """非门：将同一信号接到与非门的两个输入端。"""
        return LogicGate.nand_gate(a, a)

    @staticmethod
    def and_gate(a: Bit, b: Bit) -> Bit:
        """与门：把与非门的输出再取反一次。"""
        result = LogicGate.nand_gate(a, b)
        return LogicGate.not_gate(result)

    @staticmethod
    def or_gate(a: Bit, b: Bit) -> Bit:
        """或门：根据德摩根定律，先分别取反，再接入与非门。"""
        not_a = LogicGate.not_gate(a)
        not_b = LogicGate.not_gate(b)
        return LogicGate.nand_gate(not_a, not_b)

    @staticmethod
    def nor_gate(a: Bit, b: Bit) -> Bit:
        """或非门：只有两个输入都为 0 时才输出 1。"""
        return LogicGate.not_gate(LogicGate.or_gate(a, b))

    @staticmethod
    def xor_gate(a: Bit, b: Bit) -> Bit:
        """异或门：两个输入不同时输出 1。"""
        # 共用第一个与非门的输出，整个电路只需四个与非门。
        not_both = LogicGate.nand_gate(a, b)
        left = LogicGate.nand_gate(a, not_both)
        right = LogicGate.nand_gate(b, not_both)
        return LogicGate.nand_gate(left, right)

    @staticmethod
    def xnor_gate(a: Bit, b: Bit) -> Bit:
        """同或门：将异或结果取反，两个输入相同时输出 1。"""
        return LogicGate.not_gate(LogicGate.xor_gate(a, b))


if __name__ == "__main__":
    zero = Bit(False)
    one = Bit(True)
    print("A B | NAND NOT(A) AND OR NOR XOR XNOR")
    for a in (zero, one):
        for b in (zero, one):
            nand = LogicGate.nand_gate(a, b)
            not_a = LogicGate.not_gate(a)
            both = LogicGate.and_gate(a, b)
            either = LogicGate.or_gate(a, b)
            nor = LogicGate.nor_gate(a, b)
            xor = LogicGate.xor_gate(a, b)
            xnor = LogicGate.xnor_gate(a, b)
            print(f"{a} {b} |   {nand}     {not_a}     {both}   {either}   {nor}   {xor}   {xnor}")
