import unittest

if __package__:
    from .logic_gate import Bit, LogicGate
else:
    from logic_gate import Bit, LogicGate


class LogicGateTests(unittest.TestCase):
    def test_truth_table(self):
        # 每行依次为 A、B、NAND、NOT(A)、AND、OR、NOR、XOR、XNOR。
        for x, y, *expected in [
            (0, 0, 1, 1, 0, 0, 1, 0, 1),
            (0, 1, 1, 1, 0, 1, 0, 1, 0),
            (1, 0, 1, 0, 0, 1, 0, 1, 0),
            (1, 1, 0, 0, 1, 1, 0, 0, 1),
        ]:
            with self.subTest(a=x, b=y):
                a, b = Bit(bool(x)), Bit(bool(y))
                results = [
                    LogicGate.nand_gate(a, b), LogicGate.not_gate(a),
                    LogicGate.and_gate(a, b), LogicGate.or_gate(a, b),
                    LogicGate.nor_gate(a, b), LogicGate.xor_gate(a, b),
                    LogicGate.xnor_gate(a, b),
                ]
                for result in results:
                    self.assertIsInstance(result, Bit)
                    self.assertIsNot(result, a)
                    self.assertIsNot(result, b)
                self.assertEqual([int(r) for r in results], expected)
                self.assertEqual((int(a), int(b)), (x, y))

    def test_invalid_inputs(self):
        bit = Bit(False)
        with self.assertRaises(TypeError):
            LogicGate.not_gate(True)
        for gate in (LogicGate.nand_gate, LogicGate.and_gate, LogicGate.or_gate,
                     LogicGate.nor_gate, LogicGate.xor_gate, LogicGate.xnor_gate):
            with self.subTest(gate=gate.__name__):
                with self.assertRaises(TypeError):
                    gate(0, bit)
                with self.assertRaises(TypeError):
                    gate(bit, False)


if __name__ == "__main__":
    unittest.main()
