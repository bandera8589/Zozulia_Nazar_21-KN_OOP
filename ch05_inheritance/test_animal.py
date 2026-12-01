"""Тести до задачі 5.1."""
import unittest

from ch05_inheritance.animal import Animal, Cat, Cow, Dog


class TestAnimal(unittest.TestCase):
    """Тести ієрархії Animal."""

    def test_speak(self):
        """Кожен нащадок має свій звук."""
        self.assertEqual(Dog("a").speak(), "Гав!")
        self.assertEqual(Cat("a").speak(), "Няв!")
        self.assertEqual(Cow("a").speak(), "Му!")

    def test_intro_uses_child_speak(self):
        """intro() базового класу використовує speak() нащадка."""
        self.assertEqual(Dog("Рекс").intro(), "Рекс каже: Гав!")

    def test_base_class_default(self):
        """Базова тварина мовчить."""
        self.assertEqual(Animal("X").intro(), "X каже: ...")

    def test_isinstance(self):
        """Нащадки є тваринами, але не одне одним."""
        d = Dog("a")
        self.assertIsInstance(d, Animal)
        self.assertNotIsInstance(d, Cat)


if __name__ == "__main__":
    unittest.main()
