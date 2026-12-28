"""一个可读写的比特。逻辑运算返回新对象，写操作修改原对象。"""


class Bit:
    """用 False 表示 0，用 True 表示 1。"""

    def __init__(self, value: bool = False):
        # 创建对象时也通过 write 检查输入，避免重复写判断逻辑。
        self.write(value)

    @staticmethod
    def is_valid_bit(value: object) -> bool:
        # 只检查传入的值，无须读取当前对象，因此不需要 self。
        return isinstance(value, bool)

    def read(self) -> bool:
        """读取当前值，不修改它。"""
        return self._value

    def write(self, value: bool) -> None:
        """先检查，再保存。检查失败时，原来的值保持不变。"""
        if not self.is_valid_bit(value):
            raise TypeError(f"Bit 只接受 True 或 False，收到的是 {type(value).__name__}")
        self._value = value

    def set(self) -> None:
        """置位。"""
        self.write(True)

    def clear(self) -> None:
        """清零。"""
        self.write(False)

    def flip(self) -> None:
        """读取当前值，取反，再写回同一个对象。"""
        self.write(not self.read())

    def toggle(self) -> None:
        """保留最初练习中的方法名。"""
        self.flip()

    # 下面四个方法只读取当前状态，不修改 _value。
    def __str__(self) -> str:
        """print(bit) 和 str(bit) 使用的字符串。"""
        return "1" if self.read() else "0"

    def __int__(self) -> int:
        """int(bit) 把 True 转为整数 1，把 False 转为整数 0。"""
        return int(self.read())

    def __bool__(self) -> bool:
        """bool(bit) 和 if bit 使用实际保存的布尔值。"""
        return self.read()

    def __repr__(self) -> str:
        """repr(bit) 同时显示类名和内部状态，方便调试。"""
        return f"Bit({self.read()})"

    # 逻辑门返回新的 Bit，不改变输入。其他门都用与非门组合。
    def nand(self, other: "Bit") -> "Bit":
        if not isinstance(other, Bit):
            raise TypeError("逻辑门的两个输入都必须是 Bit 对象")
        return Bit(not (self.read() and other.read()))

    def __invert__(self) -> "Bit":
        # ~a：非
        return self.nand(self)

    def __and__(self, other: "Bit") -> "Bit":
        # a & b：与
        return ~self.nand(other)

    def __or__(self, other: "Bit") -> "Bit":
        # a | b：或
        if not isinstance(other, Bit):
            return NotImplemented
        return (~self).nand(~other)

    def __xor__(self, other: "Bit") -> "Bit":
        # a ^ b：异或
        # 四个 NAND 共用第一个门的结果，对应笔记中的电路图。
        not_both = self.nand(other)
        left = self.nand(not_both)
        right = other.nand(not_both)
        return left.nand(right)
