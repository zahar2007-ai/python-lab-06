def max_depth(data):
    """Вернуть глубину списка. Для другого типа вызвать TypeError."""
    if not isinstance(data, list):
        raise TypeError("Нужен список")
    depth = 1
    for item in data:
        if isinstance(item, list):
            depth = max(depth, 1 + max_depth(item))
    return depth


def main():
    """Продемонстрировать базу и вложенные вызовы."""
    for data, expected in [([], 1), ([0], 1), ([[1]], 2),
                           ([1, [2]], 2), ([[], [[3]]], 3)]:
        actual = max_depth(data)
        print(data, actual)
        assert actual == expected


if __name__ == "__main__":
    raise SystemExit(main())
