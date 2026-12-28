import unittest

from core.bit import Bit


class BitTests(unittest.TestCase):
    def test_conversions(self):
        for value, number in [(False, 0), (True, 1)]:
            with self.subTest(value=value):
                bit = Bit(value)
                self.assertEqual(str(bit), str(number))
                self.assertEqual(int(bit), number)
                self.assertIs(bool(bit), value)
                self.assertEqual(repr(bit), f"Bit({value})")
                self.assertIs(bit.read(), value)

    def test_switch(self):
        bit = Bit()
        self.assertIs(bit.read(), False)
        bit.set()
        self.assertIs(bit.read(), True)
        self.assertTrue(bit)
        bit.flip()
        self.assertIs(bit.read(), False)
        self.assertFalse(bit)
        bit.flip()
        self.assertEqual(str(bit), "1")
        bit.clear()
        self.assertIs(bit.read(), False)
        for value in (True, False):
            self.assertTrue(Bit.is_valid_bit(value))
            bit.write(value)
            self.assertIs(bit.read(), value)

    def test_toggle_and_flip(self):
        bit = Bit()
        bit.toggle()
        self.assertIs(bit.read(), True)
        bit.flip()
        self.assertIs(bit.read(), False)

    def test_independent_bits(self):
        a, b = Bit(), Bit()
        a.flip()
        self.assertIs(a.read(), True)
        self.assertIs(b.read(), False)

    def test_invalid_input(self):
        for value in (0, 1, -1, 10, 0.0, "True", None):
            with self.subTest(value=value):
                self.assertFalse(Bit.is_valid_bit(value))
                with self.assertRaises(TypeError):
                    Bit(value)
                for original in (True, False):
                    bit = Bit(original)
                    with self.assertRaises(TypeError):
                        bit.write(value)
                    self.assertIs(bit.read(), original)

    def test_truth_table(self):
        # 每行依次为 A、B、与非、非A、与、或、异或。
        for x, y, *expected in [
            (0, 0, 1, 1, 0, 0, 0),
            (0, 1, 1, 1, 0, 1, 1),
            (1, 0, 1, 0, 0, 1, 1),
            (1, 1, 0, 0, 1, 1, 0),
        ]:
            a, b = Bit(bool(x)), Bit(bool(y))
            results = [a.nand(b), ~a, a & b, a | b, a ^ b]
            self.assertEqual([r.read() for r in results], expected)
            self.assertEqual((a.read(), b.read()), (x, y))


if __name__ == "__main__":
    unittest.main()
