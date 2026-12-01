"""Тести до задачі 1.6."""
import unittest

from ch01_classes.light_switch import LightSwitch


class TestLightSwitch(unittest.TestCase):
    """Тести класу LightSwitch."""

    def test_initially_off(self):
        """Початково вимкнено, перемикань немає."""
        s = LightSwitch()
        self.assertEqual((s.is_on(), s.switches()), (False, 0))

    def test_toggle_twice(self):
        """Два перемикання повертають початковий стан."""
        s = LightSwitch()
        s.toggle()
        self.assertTrue(s.is_on())
        s.toggle()
        self.assertFalse(s.is_on())
        self.assertEqual(s.switches(), 2)

    def test_independent(self):
        """Вимикачі не залежать один від одного."""
        a, b = LightSwitch(), LightSwitch()
        a.toggle()
        self.assertFalse(b.is_on())


if __name__ == "__main__":
    unittest.main()
