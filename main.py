"""MyCPU-8 的演示入口。"""

import argparse

from core.bit import Bit
from digital.gates import LogicGate


def show_bit() -> None:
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


def show_gates() -> None:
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


def main() -> None:
    parser = argparse.ArgumentParser(description="演示比特读写与七种逻辑门")
    parser.add_argument("demo", nargs="?", choices=["bit", "gates", "all"], default="all")
    args = parser.parse_args()
    if args.demo in ("bit", "all"):
        show_bit()
    if args.demo in ("gates", "all"):
        show_gates()


if __name__ == "__main__":
    main()
