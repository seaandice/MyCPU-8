"""兼容早期练习。新代码请使用下方的正式导入路径。"""

if not __package__:
    # 直接运行旧文件时，Python 默认只搜索脚本所在的子目录。
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from core.bit import Bit
from digital.gates import LogicGate


if __name__ == "__main__":
    from main import show_gates
    show_gates()
