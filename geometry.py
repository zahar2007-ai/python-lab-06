import math


def rectangle_area(a, b):
    """Площадь прямоугольника с положительными сторонами."""
    return a * b


def triangle_area(base, height):
    """Площадь по положительным основанию и высоте."""
    return base * height / 2


def circle_area(radius):
    """Площадь круга положительного радиуса."""
    return math.pi * radius ** 2


def cylinder_areas(radius, height):
    """Боковая и полная площади при положительных размерах."""
    side = 2 * math.pi * radius * height
    return side, side + 2 * circle_area(radius)


def main():
    """Проверить размеры и вывести результат с точностью до сотых."""
    figure = input("rectangle, triangle, circle, cylinder: ").strip()
    if figure not in {"rectangle", "triangle", "circle", "cylinder"}:
        print("Неизвестная фигура")
        return 1
    try:
        sizes = [float(input("Первый размер: "))]
        if figure != "circle":
            sizes.append(float(input("Второй размер: ")))
        if any(not math.isfinite(x) or x <= 0 for x in sizes):
            raise ValueError
    except ValueError:
        print("Ошибка размера")
        return 1
    match figure:
        case "cylinder":
            side, full = cylinder_areas(*sizes)
            print(f"Боковая: {side:.2f}, полная: {full:.2f}")
            return 0
        case "rectangle":
            result = rectangle_area(*sizes)
        case "triangle":
            result = triangle_area(*sizes)
        case "circle":
            result = circle_area(*sizes)
    print(f"Площадь: {result:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
