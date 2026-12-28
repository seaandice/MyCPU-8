# 01 · 从开关到 Python 的 Bit 类

[学习计划](../README.md) · [下一篇：逻辑门](02-gates.md)

一个比特只有两种状态。约定低电平为 0，高电平为 1，代码中用 False 和 True 表示。两个比特有 00、01、10、11 四种组合，n 位有 2ⁿ 种组合。八位组成一个字节，按无符号整数读时范围是 0～255。

## 从一次翻转理解赋值

```python
bit = False
print(not bit)   # True
print(bit)       # False，刚才只打印了计算结果
bit = not bit    # 把结果写回
print(bit)       # True
```

连续翻转偶数次会回到原值。把操作放进函数后，`return` 将结果交给调用者，`print` 只负责显示。调用者要用赋值保存函数返回的新值，或者让实例方法修改自身状态。

## 跟踪一次对象创建和写入

```mermaid
flowchart LR
    A["Bit(True)"] --> B["__init__ 初始化"]
    B --> C["write 检查类型"]
    C -->|合法| D["self._value 保存状态"]
    C -->|非法| E["抛出异常"]
    D --> F["read 读取"]
```

| 写法 | 执行时发生了什么 |
| --- | --- |
| `class Bit` | 定义一种类型。每次调用 Bit() 都创建独立实例 |
| `__init__(self, value=False)` | 初始化新实例，省略参数时使用 False |
| `self._value` | 当前实例保存的数据。单下划线表示约定供内部使用 |
| `@staticmethod` | 调用时不自动传入实例。合法性检查只需要待检查的值 |
| `def read(self) -> bool` | self 接收实例，箭头提示返回类型，实际返回靠 return |
| `if not is_valid_bit(value)` | 判断输入不合法。直接写 if not value 会把合法的 False 也拦下 |

**容易混淆的两件事。** `True == 1` 成立，但 `isinstance(1, bool)` 为假。项目只接受布尔值。类型注解提供提示，真正拒绝非法输入的是运行时检查。

### 统一使用一个 Bit

正式代码在 [core/bit.py](../core/bit.py)。`flip()` 和早期练习中的 `toggle()` 都修改当前对象。逻辑运算 `~a` 会返回另一个 Bit，保留 a 的原值。

构造和写入只接受 `True` 或 `False`。整数 0 和 1 也会触发 `TypeError`。对照[练习原稿](learning/Bit练习原稿.md)时，注意旧版捕获的是 `ValueError`。

```python
from core.bit import Bit

a = Bit(True)
try:
    a.write(10)
except TypeError as error:
    print(error)
assert a.read() is True
```

执行到 raise 时，Python 跳过 try 中剩余的代码，寻找匹配的 except。检查在赋值之前，所以原值没有改变。上面的 assert 在条件为假时报告失败。

## 同一个对象，四种读法

| 调用 | 特殊方法 | Bit(False) 的结果 |
| --- | --- | --- |
| str(a) | __str__ | 字符串 "0" |
| int(a) | __int__ | 整数 0 |
| bool(a) | __bool__ | False |
| repr(a) | __repr__ | 字符串 "Bit(False)" |

转换不该改变内部状态。没有定义 __bool__ 或 __len__ 时，普通对象默认被视为真。实现 __bool__ 时直接返回 self.read()，调用 bool(self) 会反复进入同一个方法。
