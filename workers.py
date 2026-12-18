def get_worker(reference_year):
    """Прочитать данные работника, при ошибке вернуть None."""
    name = input("Фамилия и инициалы: ").strip()
    post = input("Должность: ").strip()
    try:
        year = int(input("Год приёма: "))
        if not name or not post or not 1 <= year <= reference_year:
            raise ValueError
    except ValueError:
        print("Ошибка записи")
        return None
    return {"name": name, "post": post, "year": year}


def sort_workers(staff):
    """Создать список работников по алфавиту без изменения staff."""
    return sorted(staff, key=lambda row: row["name"].casefold())


def select_workers(staff, period, reference_year):
    """Вернуть записи со стажем строго больше неотрицательного period."""
    return [row for row in staff if reference_year - row["year"] > period]


def display_workers(staff):
    """Вывести все поля работников по порядку."""
    if not staff:
        print("Список пуст")
    for i, row in enumerate(staff, 1):
        print(i, row["name"], row["post"], row["year"])


def display_help():
    """Показать команды."""
    print("add, list, select N, help, exit. N — годы")


def main():
    """Обрабатывать команды и хранить список до выхода."""
    try:
        reference_year = int(input("Отчётный год: "))
        if not 1 <= reference_year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка года")
        return 1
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
                row = get_worker(reference_year)
                if row is not None:
                    records.append(row)
                    records = sort_workers(records)
            case ["list"]:
                display_workers(records)
            case ["select", text]:
                try:
                    threshold = int(text)
                    if threshold < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка порога")
                    continue
                selected = select_workers(records, threshold, reference_year)
                if records and not selected:
                    print("Совпадений нет")
                else:
                    display_workers(selected)
            case _:
                print("Ошибка команды")


if __name__ == "__main__":
    raise SystemExit(main())
