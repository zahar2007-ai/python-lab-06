from functools import lru_cache


def factorial(number):
    """Для целого n >= 0 вернуть n!, при отрицательном n вызвать ValueError."""
    if number < 0:
        raise ValueError("Отрицательное число")
    if number == 0:
        return 1
    return number * factorial(number - 1)


def fib_plain(number):
    """Вычислить F(n) для целого n >= 0 двумя рекурсивными вызовами."""
    if number < 2:
        return number
    return fib_plain(number - 1) + fib_plain(number - 2)


@lru_cache(maxsize=None)
def fib_cached(number):
    """Вычислить F(n) при n >= 0, сохраняя ответы в кеше."""
    if number < 2:
        return number
    return fib_cached(number - 1) + fib_cached(number - 2)


def fib_iterative(number):
    """Получить F(n) циклом для целого n >= 0."""
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous


def main():
    """Сравнить три реализации на входе от 0 до 20."""
    try:
        n = int(input("n: "))
        if not 0 <= n <= 20:
            raise ValueError
    except ValueError:
        print("Ошибка ввода")
        return 1
    fib_cached.cache_clear()
    values = fib_plain(n), fib_cached(n), fib_iterative(n)
    print("Факториал:", factorial(n))
    print("Фибоначчи:", values)
    print("Результаты совпали:", len(set(values)) == 1)
    print("Кеш:", fib_cached.cache_info())
    fib_cached(n)
    print("Повтор:", fib_cached.cache_info())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
