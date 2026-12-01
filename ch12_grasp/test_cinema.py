"""Перевірки до задачі 12.10 (через assert)."""
import unittest

from ch12_grasp.cinema import Session, Standard, Vip
from ch12_grasp.cinema_flow import BookingController, BookingRepository


def make():
    """Створює сеанс, репозиторій і контролер."""
    repo = BookingRepository()
    return Session("Фільм", ["A1", "A2"], 100), repo, BookingController(repo)


class TestCinema(unittest.TestCase):
    """Перевірки відповідальностей."""

    def test_successful_booking(self):
        """Бронювання зберігається, ціна залежить від правила."""
        session, repo, controller = make()
        assert controller.book(session, "A1", Standard()) == {
            "ok": True, "price": 100}
        assert controller.book(session, "A2", Vip())["price"] == 150
        assert len(repo.all()) == 2

    def test_taken_seat(self):
        """Зайняте місце — {"ok": False, ...}, у сховищі нічого нового."""
        session, repo, controller = make()
        controller.book(session, "A1", Standard())
        answer = controller.book(session, "A1", Vip())
        assert answer["ok"] is False and "зайняте" in answer["error"]
        assert len(repo.all()) == 1

    def test_unknown_seat(self):
        """Неіснуюче місце — також відповідь із помилкою."""
        session, repo, controller = make()
        answer = controller.book(session, "Z9", Standard())
        assert answer["ok"] is False and "не існує" in answer["error"]
        assert repo.all() == ()


if __name__ == "__main__":
    unittest.main()
