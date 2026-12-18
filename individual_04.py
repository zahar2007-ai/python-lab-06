def positive(data):
    """Вернуть положительные числа с сохранением повторов и порядка."""
    return list(filter(lambda x: x > 0, data))


def by_loop(data):
    """Проверить отбор независимым циклом."""
    result = []
    for value in data:
        if value > 0:
            result.append(value)
    return result


def main():
    """Сравнить результаты на пяти входах."""
    for data in [[3, -4, 1], [], [5], [-1, 0, 2, 2], [0, -0.5, 0.5]]:
        result = positive(data)
        print(data, result, result == by_loop(data))
        assert result == by_loop(data)


if __name__ == "__main__":
    raise SystemExit(main())
