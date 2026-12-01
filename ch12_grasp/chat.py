"""Задача 12.8: Indirection."""


class ChatUser:
    """Користувач: знає лише кімнату, але не інших користувачів."""

    def __init__(self, name):
        """Створює користувача поза кімнатою."""
        self.name = name
        self.inbox = []
        self._room = None

    def say(self, text):
        """Надсилає повідомлення в кімнату; поза кімнатою — RuntimeError."""
        if self._room is None:
            raise RuntimeError(f"{self.name} не в кімнаті")
        self._room.broadcast(self, text)

    def receive(self, sender, text):
        """Приймає повідомлення від відправника."""
        self.inbox.append(f"{sender.name}: {text}")


class ChatRoom:
    """GRASP — Indirection: посередник між користувачами; саме кімната
    знає учасників, тому вони не залежать один від одного."""

    def __init__(self):
        """Створює порожню кімнату."""
        self._users = []

    def join(self, user):
        """Додає користувача до кімнати."""
        if user in self._users:
            raise ValueError("Користувач уже в кімнаті")
        self._users.append(user)
        user._room = self

    def leave(self, user):
        """Виводить користувача з кімнати."""
        self._users.remove(user)
        user._room = None

    def broadcast(self, sender, text):
        """Розсилає повідомлення всім, крім відправника."""
        for user in self._users:
            if user is not sender:
                user.receive(sender, text)


def demo():
    """Показує розсилку."""
    room = ChatRoom()
    a, b, c = ChatUser("А"), ChatUser("Б"), ChatUser("В")
    for user in (a, b, c):
        room.join(user)
    a.say("Привіт!")
    print(a.inbox, b.inbox, c.inbox)


if __name__ == "__main__":
    demo()
