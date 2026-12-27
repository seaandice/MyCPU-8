"""一个比特的模拟。直接运行本文件可以看到读写和异常处理示例。"""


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
        middle = self.nand(other)
        return self.nand(middle).nand(other.nand(middle))


# 仅在直接运行本文件时执行，其他程序导入 Bit 时不会执行。
if __name__ == "__main__":
    bit = Bit()
    print("初始值：", bit.read())
    bit.set()
    print("置位后：", bit.read())
    bit.flip()
    print("翻转后：", bit.read())
    bit.write(True)
    print("写入 True 后：", bit.read())

    try:
        bit.write(10)
    except TypeError as error:
        print("写入失败：", error)

    print("失败后仍为：", bit.read())
    bit.clear()
    print("清零后：", bit.read())
