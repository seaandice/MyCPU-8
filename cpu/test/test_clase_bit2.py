# bit封装成类

class Bit:
    def __init__(self,value:bool = False):# 创建对象时也通过 write 检查输入，避免重复写判断逻辑。
        self.write(value)

    @staticmethod #静态方法不需要访问类的实例或类本身，它们只是属于类的函数。静态方法使用@staticmethod装饰器来定义。
    def is_valid_bit(value:object) -> bool:
        return isinstance(value,bool)

    #读取bit值
    def read(self) -> bool:
        return self._value

    #写入bit值
    def write(self, value:bool):
        if not self.is_valid_bit(value):
            raise ValueError("Invalid bit value")
        self._value = value

    #置位
    def set(self)-> None:
        self._value = True

    #清零
    def clear(self)-> None:
        self._value = False 

    #反转bit
    def toggle(self)-> None:
        self._value = not self._value

    # 将bit转换为字符串
    def __str__(self) -> str:
        return "1" if self.read() else "0"

    # 将bit转换为整数
    def __int__(self) -> int:
        return int(self.read())

    # 将bit转换为bool类型
    def __bool__(self) -> bool:
        return self.read()

    # 查看对象信息
    def __repr__(self) -> str:
        return f"Bit({self.read()})"


# 直接运行时演示类型转换，导入 Bit 时不执行。
if __name__ == "__main__":
    bit = Bit()
    print(bit)         # 0

    bit = Bit(True)
    print(int(bit))    # 1
    print(bool(bit))   # True
    print(repr(bit))   # Bit(True)
