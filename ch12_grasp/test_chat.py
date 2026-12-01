"""Перевірки до задачі 12.8 (через assert)."""
import unittest

from ch12_grasp.chat import ChatRoom, ChatUser


def make_room():
    """Кімната з трьома користувачами."""
    room = ChatRoom()
    users = [ChatUser(name) for name in "АБВ"]
    for user in users:
        room.join(user)
    return room, users


class TestChat(unittest.TestCase):
    """Перевірки Indirection."""

    def test_broadcast_excludes_sender(self):
        """Усі, крім відправника, отримують повідомлення."""
        _, (a, b, c) = make_room()
        a.say("Привіт")
        assert a.inbox == []
        assert b.inbox == c.inbox == ["А: Привіт"]

    def test_leave_stops_messages(self):
        """Після leave повідомлення не надходять."""
        room, (a, b, c) = make_room()
        room.leave(c)
        a.say("Привіт")
        assert c.inbox == [] and len(b.inbox) == 1

    def test_say_outside_room(self):
        """say поза кімнатою — RuntimeError."""
        room, (a, _, _) = make_room()
        room.leave(a)
        try:
            a.say("ніхто не почує")
        except RuntimeError:
            return
        raise AssertionError("очікувався RuntimeError")

    def test_double_join(self):
        """Повторний вхід відхиляється."""
        room, (a, _, _) = make_room()
        try:
            room.join(a)
        except ValueError:
            return
        raise AssertionError("очікувався ValueError")


if __name__ == "__main__":
    unittest.main()
