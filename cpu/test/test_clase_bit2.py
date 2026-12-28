"""兼容早期练习。新代码请使用下方的正式导入路径。"""

if not __package__:
    # 直接运行旧文件时，Python 默认只搜索脚本所在的子目录。
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.bit import Bit


if __name__ == "__main__":
    bit = Bit()
    print(bit)         # 0

    bit = Bit(True)
    print(int(bit))    # 1
    print(bool(bit))   # True
    print(repr(bit))   # Bit(True)
