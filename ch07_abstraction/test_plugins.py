"""Тести до задачі 7.9."""
import unittest

from ch07_abstraction.plugins import (
    Plugin, PluginManager, StripPlugin, UpperPlugin)


class TestPlugins(unittest.TestCase):
    """Тести плагінів."""

    def test_abstract(self):
        """Plugin() створити не можна."""
        with self.assertRaises(TypeError):
            Plugin()

    def test_run_all_in_order(self):
        """Плагіни застосовуються по черзі."""
        m = PluginManager()
        m.register(StripPlugin)
        m.register(UpperPlugin)
        self.assertEqual(m.run_all("  ab "), "AB")
        self.assertEqual(m.names(), ["strip", "upper"])

    def test_register_rejects_non_plugins(self):
        """Не підклас Plugin — TypeError."""
        m = PluginManager()
        for bad in (int, "text", UpperPlugin()):
            with self.assertRaises(TypeError):
                m.register(bad)

    def test_no_plugins(self):
        """Без плагінів дані не змінюються."""
        self.assertEqual(PluginManager().run_all("x"), "x")


if __name__ == "__main__":
    unittest.main()
