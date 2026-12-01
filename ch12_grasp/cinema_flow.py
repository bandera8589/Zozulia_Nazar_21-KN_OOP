"""Сховище й контролер бронювання (задача 12.10)."""
from ch12_grasp.cinema import SeatError, Session, Standard, Vip


class BookingRepository:
    """GRASP — Pure Fabrication: зберігає бронювання."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._bookings = []

    def save(self, booking):
        """Зберігає бронювання."""
        self._bookings.append(booking)

    def all(self):
        """Усі бронювання (кортеж)."""
        return tuple(self._bookings)


class BookingController:
    """GRASP — Controller: перетворює помилки на відповіді."""

    def __init__(self, repository):
        """Приймає репозиторій."""
        self._repository = repository

    def book(self, session, seat, rule):
        """Бронює місце; повертає словник-відповідь."""
        try:
            booking = session.book(seat, rule)
        except SeatError as error:
            return {"ok": False, "error": str(error)}
        self._repository.save(booking)
        return {"ok": True, "price": booking.price}


def demo():
    """Показує бронювання."""
    session = Session("Фільм", ["A1", "A2"], 100)
    controller = BookingController(BookingRepository())
    print(controller.book(session, "A1", Vip()))
    print(controller.book(session, "A1", Standard()))
    print(controller.book(session, "Z9", Standard()))


if __name__ == "__main__":
    demo()
