"""Задача 8.9: файлова система (рекурсивна композиція)."""


class File:
    """Файл із розміром."""

    def __init__(self, name, size):
        """Створює файл."""
        if size < 0:
            raise ValueError("Розмір не може бути від'ємним")
        self.name = name
        self.size = size

    def total_size(self):
        """Розмір файлу."""
        return self.size

    def count_files(self):
        """Один файл."""
        return 1


class Folder:
    """Тека, що містить файли та інші теки."""

    def __init__(self, name):
        """Створює порожню теку."""
        self.name = name
        self._children = []

    def add(self, item):
        """Додає файл або теку."""
        if not isinstance(item, (File, Folder)):
            raise TypeError("Додавати можна лише File або Folder")
        self._children.append(item)

    def total_size(self):
        """Сумарний розмір усього вмісту."""
        return sum(child.total_size() for child in self._children)

    def count_files(self):
        """Кількість файлів у всіх вкладених теках."""
        return sum(child.count_files() for child in self._children)

    def find(self, name):
        """Шлях до першого файлу з таким ім'ям або None."""
        for child in self._children:
            if isinstance(child, File) and child.name == name:
                return f"{self.name}/{name}"
            if isinstance(child, Folder):
                found = child.find(name)
                if found:
                    return f"{self.name}/{found}"
        return None


def demo():
    """Показує дерево з вкладеною текою."""
    root, docs = Folder("root"), Folder("docs")
    root.add(File("a.txt", 10))
    root.add(docs)
    docs.add(File("b.pdf", 200))
    print(root.total_size(), root.count_files(), root.find("b.pdf"))


if __name__ == "__main__":
    demo()
