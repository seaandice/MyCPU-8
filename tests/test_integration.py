"""验证不同模块能否直接连接，结构调整后仍可使用早期练习。"""

import unittest

from core.bit import Bit
from digital.gates import LogicGate


class IntegrationTests(unittest.TestCase):
    def test_old_imports_use_the_same_bit(self):
        from cpu.bit import Bit as OldBit
        from cpu.test.logic_gate import Bit as GateBit, LogicGate as OldGate
        from cpu.test.test_clase_bit2 import Bit as PracticeBit

        self.assertIs(OldBit, Bit)
        self.assertIs(GateBit, Bit)
        self.assertIs(PracticeBit, Bit)
        self.assertIs(OldGate, LogicGate)
        # 重构前，这一行调用会抛出 TypeError。
        result = OldGate.nand_gate(OldBit(True), OldBit(False))
        self.assertIs(result.read(), True)

    def test_gate_output_can_drive_another_gate(self):
        a, b = Bit(True), Bit(False)
        signal = LogicGate.nand_gate(a, b)
        result = LogicGate.not_gate(signal)
        self.assertIs(result.read(), False)
        signal.clear()
        self.assertIs(result.read(), False)
        self.assertIs(a.read(), True)
        self.assertIs(b.read(), False)

    def test_one_signal_can_feed_both_inputs(self):
        for value in (True, False):
            a = Bit(value)
            result = LogicGate.nand_gate(a, a)
            self.assertIs(result.read(), not value)
            self.assertIs(a.read(), value)
