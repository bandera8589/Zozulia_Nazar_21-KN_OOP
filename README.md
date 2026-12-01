# ООП: практичні роботи (розділи 1–13)

Розв'язки задач з файлів `практика.md` курсу. Мова — Python 3
(основна мова курсу), тести — вбудований `unittest` (запускаються й
через `pytest`).

## Запуск

```bash
# усі тести (574 перевірки)
python3 -m unittest discover -t . -p "test_*.py"

# тести одного розділу
python3 -m unittest discover -t . -s ch05_inheritance -p "test_*.py"

# демонстрація конкретної задачі (кожен модуль має demo())
python3 -m ch01_classes.point

# перевірка правил «чистого коду» (файл ≤ 100 рядків, метод ≤ 20 рядків,
# ≤ 3 параметрів, рядок ≤ 79 символів, ≤ 10 публічних методів, вкладеність ≤ 3)
python3 tools/check_style.py .
```

## Структура

У кожній папці розділу: модуль із розв'язком (`<назва>.py`, у кінці —
функція `demo()` з показом на кількох об'єктах) і тести `test_<назва>.py`.
Якщо розв'язок не вміщувався у 100 рядків, його розділено на кілька
файлів (наприклад, `library.py`, `library_models.py`, `library_errors.py`).

| Розділ | Задачі → файли |
|--------|----------------|
| `ch01_classes` | 1.1 `point`, 1.2 `rectangle`, 1.3 `counter`, 1.4 `book`, 1.5 `student`, 1.6 `light_switch`, 1.7 `stack`, 1.8 `product`, 1.9 `car`, 1.10 `library` |
| `ch02_constructors` | 2.1 `employee`, 2.2 `temperature`, 2.3 `date_utils`, 2.4 `math_utils`, 2.5 `config`, 2.6 `ticket`, 2.7 `money`, 2.8 `person`, 2.9 `pizza`, 2.10 `registry` |
| `ch03_encapsulation` | 3.1 `bank_account`, 3.2 `temperature`, 3.3 `person`, 3.4 `password`, 3.5 `rectangle`, 3.6 `thermostat`, 3.7 `inventory`, 3.8 `student`, 3.9 `circle`, 3.10 `email` |
| `ch04_magic_methods` | 4.1 `vector`, 4.2 `fraction`, 4.3 `time_of_day`, 4.4 `matrix`, 4.5 `complex_number`, 4.6 `polynomial`, 4.7 `playlist`, 4.8 `version`, 4.9 `money`, 4.10 `bag` |
| `ch05_inheritance` | 5.1 `animal`, 5.2 `vehicle`, 5.3 `employee`, 5.4 `shape`, 5.5 `account`, 5.6 `person`, 5.7 `movers`, 5.8 `mixins`, 5.9 `stack`, 5.10 `game` |
| `ch06_polymorphism` | 6.1 `shapes`, 6.2 `notifiers`, 6.3 `duck_typing`, 6.4 `payments`, 6.5 `formatters`, 6.6 `dispatch`, 6.7 `media`, 6.8 `generics`, 6.9 `documents`, 6.10 `characters` |
| `ch07_abstraction` | 7.1 `shapes`, 7.2 `reports`, 7.3 `storage`, 7.4 `vehicles`, 7.5 `drawable`, 7.6 `repository`, 7.7 `loggers`, 7.8 `countdown`, 7.9 `plugins`, 7.10 `files` |
| `ch08_composition` | 8.1 `car`, 8.2 `computer`, 8.3 `library`, 8.4 `team`, 8.5 `order`, 8.6 `stack`, 8.7 `notifier`, 8.8 `components`, 8.9 `filesystem`, 8.10 `playlist` |
| `ch09_exceptions` | 9.1 `bank_errors`, 9.2 `validation`, 9.3 `config`, 9.4 `retry`, 9.5 `transaction`, 9.6 `resources`, 9.7 `contracts`, 9.8 `interval`, 9.9 `result`, 9.10 `layers` |
| `ch10_collections` | 10.1 `dataclasses_basics`, 10.2 `money`, 10.3 `cart`, 10.4 `iterators`, 10.5 `generators`, 10.6 `sorted_list`, 10.7 `bst`, 10.8 `tasks`, 10.9 `employees`, 10.10 `inventory` |
| `ch11_uml_solid` | 11.1 `library*`, 11.2–11.3 `розв'язки-діаграми.md` (+ PNG), 11.4 `report*`, 11.5 `pricing` + `employee_discount`, 11.6 `shapes_lsp`, 11.7 `machines`, 11.8 `order_service`, 11.9 `payroll*`, 11.10 `registration*` |
| `ch12_grasp` | 12.1 `order`, 12.2 `course`, 12.3 `todo`, 12.4 `shipping`, 12.5 `tools`, 12.6 `tickets` + `group_ticket`, 12.7 `invoices`, 12.8 `chat`, 12.9 `rates`, 12.10 `cinema*` |
| `ch13_patterns` | 13.1 `singleton`, 13.2 `factory`, 13.3 `builder`, 13.4 `adapters`, 13.5 `beverages`, 13.6 `sorting` + `sorting_counting`, 13.7 `observer`, 13.8 `editor*`, 13.9 `order_state` + `order_context`, 13.10 `shop*` |

## Відповідність вимогам

- Розділи 1–11, 13: щонайменше 3 тести на задачу (звичайний, граничний і
  некоректний випадки).
- Розділ 12: перевірки через `assert`, у docstring класів вказано принцип GRASP.
- Розділ 11: розширення без зміни коду (O/D) показано окремими класами в
  тестах або файлах (`employee_discount.py`); тести на фейках (D).
- Розділ 13: назва патерну — у docstring; розширення без зміни існуючого
  коду — у тестах.
- Підсумковий проєкт (розділ 13, `проєкт.md`) тут не входить.
