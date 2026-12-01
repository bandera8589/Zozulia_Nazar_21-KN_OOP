"""Тести до задачі 9.5."""
import unittest

from ch09_exceptions.transaction import Database, Transaction


class TestTransaction(unittest.TestCase):
    """Тести Transaction."""

    def test_commit_on_success(self):
        """Без помилок зміни зберігаються."""
        db = Database({"a": 1})
        with Transaction(db):
            db.data["b"] = 2
        self.assertEqual(db.data, {"a": 1, "b": 2})

    def test_rollback_on_error(self):
        """При виняткові всі зміни скасовуються."""
        db = Database({"a": 1})
        with self.assertRaises(RuntimeError):
            with Transaction(db):
                db.data["a"] = 100
                db.data["b"] = 2
                raise RuntimeError("збій")
        self.assertEqual(db.data, {"a": 1})

    def test_exception_not_swallowed(self):
        """Виняток виходить назовні з тим самим типом."""
        with self.assertRaises(KeyError):
            with Transaction(Database()):
                raise KeyError("x")

    def test_nested_values_restored(self):
        """Відкочуються й зміни у вкладених об'єктах."""
        db = Database({"items": [1]})
        with self.assertRaises(ValueError):
            with Transaction(db):
                db.data["items"].append(2)
                raise ValueError
        self.assertEqual(db.data["items"], [1])

    def test_reference_preserved(self):
        """Словник data залишається тим самим об'єктом."""
        db = Database()
        ref = db.data
        with self.assertRaises(ValueError):
            with Transaction(db):
                raise ValueError
        self.assertIs(db.data, ref)


if __name__ == "__main__":
    unittest.main()
