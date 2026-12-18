import math


def median(*values):
    """Медиана конечных чисел или None. Ошибки типа и значения разделены."""
    if not values:
        return None
    for value in values:
        if type(value) not in (int, float):
            raise TypeError("Требуются числа")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Требуются конечные значения")
    ordered = sorted(values)
    i = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[i]
    return ordered[i - 1] / 2 + ordered[i] / 2


def main():
    """Ввести один ряд и вывести медиану."""
    try:
        values = [float(x) for x in input("Числа: ").split()]
        result = median(*values)
    except (TypeError, ValueError, OverflowError) as error:
        print("Ошибка:", error)
        return 1
    print("Нет данных" if result is None else f"Медиана: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
