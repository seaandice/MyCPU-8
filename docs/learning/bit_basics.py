# 反转bit
def reverse_bit(value):
    return not value

# 判断bit是否合法：
def is_valid_bit(value):
    return isinstance(value, bool)# isinstance()函数用于判断一个对象是否是一个已知的类型，类似 type()。

# 抛出异常函数
def raise_exception():
    raise Exception("Invalid bit value")# 抛出异常返回值是一个异常对象，异常对象包含了异常的类型和异常的描述信息。


if __name__ == "__main__":
    light =False

    print (light) 

    light = True

    print (light)

    bit = reverse_bit(light)
    print(bit)
    bit =10;
    try:        # try语句用于捕获异常，try语句块中的代码可能会引发异常，如果发生异常，则会跳转到except语句块中执行。
        if not is_valid_bit(bit): #if not is_valid_bit(bit)判断bit是否合法，如果不合法则抛出异常
            raise_exception()
        print(is_valid_bit(bit))
    except Exception as e: # 如果发生异常，打印异常信息
        print(e)
