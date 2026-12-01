# Розв'язки задач 11.2 та 11.3 (діаграми)

## Задача 11.2. Код → діаграма класів

```mermaid
classDiagram
    class Product {
        +str name
        -float _price
    }
    class OrderLine {
        +Product product
        +int qty
        +cost() float
    }
    class Order {
        +Customer customer
        -list _lines
        +add(product, qty)
        +pay(payment)
    }
    class Customer {
        +str name
        +list orders
    }
    class Payment {
        <<abstract>>
        +charge(amount)*
    }
    class CardPayment
    class CashPayment

    Order "1" *-- "*" OrderLine : створює сам
    OrderLine "*" o-- "1" Product : посилається
    Customer "1" -- "*" Order : замовлення
    Order ..> Payment : залежність (параметр pay)
    Payment <|-- CardPayment
    Payment <|-- CashPayment
```

Пояснення вибору зв'язків:

- **Order ◆— OrderLine (композиція, 1 до багатьох).** `Order` сам створює
  рядки в `add()` і зберігає їх у приватному `_lines`; без замовлення рядок
  не існує.
- **OrderLine ◇— Product (агрегація).** Товар передається ззовні й існує
  незалежно від рядка замовлення.
- **Customer — Order (асоціація 1 до багатьох).** `Order` має `customer`,
  `Customer` має список `orders`: зв'язок двосторонній.
- **Order ··> Payment (залежність).** `Payment` використовується лише як
  параметр методу `pay()` й не зберігається як поле.
- **Payment ◁— CardPayment, CashPayment (узагальнення).** `Payment` —
  абстрактний клас (`ABC`) з абстрактним методом `charge`; нащадки
  його реалізують.
- Видимість: `+` — публічні члени, `-` — приватні (`_price`, `_lines`).

## Задача 11.3. Сценарій → діаграма послідовності

```mermaid
sequenceDiagram
    actor User as Користувач
    participant OS as OrderService
    participant R as Repository
    participant PG as PaymentGateway
    participant N as Notifier

    User->>OS: place(order)
    OS->>R: save(order)
    R-->>OS: збережено
    OS->>PG: charge(order.amount)
    alt оплата успішна
        PG-->>OS: ok
        OS->>N: send("Замовлення оформлено")
        OS-->>User: підтвердження
    else оплату відхилено
        PG-->>OS: відмова
        OS->>R: cancel(order)
        OS-->>User: помилка оплати
    end
```

Пояснення: замовлення спершу зберігається, потім виконується оплата.
Блок `alt` розділяє два шляхи: при успіху надсилається сповіщення
(`Notifier.send`), при відмові замовлення скасовується в репозиторії
(`Repository.cancel`), а користувач отримує повідомлення про помилку.
