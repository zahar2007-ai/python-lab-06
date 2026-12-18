def read_record():
    """Прочитать один заказ, вернуть словарь либо None при ошибке."""
    order = input("Номер: ").strip()
    customer = input("Заказчик: ").strip()
    try:
        amount = int(input("Сумма в копейках: "))
        if not (order.isascii() and order.isdecimal() and customer) or amount < 0:
            raise ValueError
    except ValueError:
        print("Ошибка записи")
        return None
    return {"order": order, "customer": customer, "amount": amount}


def sort_records(records):
    """Вернуть заказы по заказчику, сохраняя исходный список."""
    return sorted(records, key=lambda row: row["customer"].casefold())


def select_records(records, threshold):
    """Отобрать без изменения заказов суммы строго выше порога в копейках."""
    return [row for row in records if row["amount"] > threshold]


def display_records(records):
    """Напечатать поля заказов и представить суммы в рублях и копейках."""
    if not records:
        print("Список пуст")
    for i, row in enumerate(records, 1):
        rub, kop = divmod(row["amount"], 100)
        print(i, "Заказ", row["order"], "Заказчик", row["customer"],
              "Сумма", f"{rub} руб. {kop:02} коп.")


def test_orders():
    """Проверить границу отбора и сохранность порядка."""
    rows = [{"order": "02", "customer": "Ян", "amount": 101},
            {"order": "01", "customer": "Ася", "amount": 100}]
    assert sort_records(rows) == [rows[1], rows[0]]
    assert select_records(rows, 100) == [rows[0]]
    assert rows[0]["order"] == "02"


def display_help():
    """Показать команды."""
    print("add, list, select N, help, exit. N — копейки")


def main():
    """Обрабатывать команды и хранить список до выхода."""
    test_orders()
    records = []
    while True:
        parts = input("Команда: ").strip().split(maxsplit=1)
        if not parts:
            continue
        parts[0] = parts[0].casefold()
        match parts:
            case ["exit"]:
                return 0
            case ["help"]:
                display_help()
            case ["add"]:
                row = read_record()
                if row is not None:
                    records.append(row)
                    records = sort_records(records)
            case ["list"]:
                display_records(records)
            case ["select", text]:
                try:
                    threshold = int(text)
                    if threshold < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка порога")
                    continue
                selected = select_records(records, threshold)
                if records and not selected:
                    print("Совпадений нет")
                else:
                    display_records(selected)
            case _:
                print("Ошибка команды")


if __name__ == "__main__":
    raise SystemExit(main())
