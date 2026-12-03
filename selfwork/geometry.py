"""Модуль для вычисления площади круга, прямоугольника, треугольника"""


def circle_area(radius: float, pi: float = 3.14159) -> float:
    """Вычисляет площадь круга по радиусу и заданной точности числа pi."""
    if radius < 0:
        raise ValueError("Значение радиуса не может быть отрицательным")
    return pi * radius**2


def rectangle_area(width: float, height: float) -> float:
    """Вычисляет площадь прямоугольника по ширине и высоте."""
    if width <= 0 or height <= 0:
        raise ValueError("Стороны прямоугольника должны быть положительными")
    return width * height


def triangle_area(base: float, height: float) -> float:
    """Вычисляет площадь треугольника по основанию и высоте."""
    if base <= 0 or height <= 0:
        raise ValueError("Основание и высота должны быть положительными")
    return 0.5 * base * height


# tests
if __name__ == "__main__":
    print(f"Площадь круга при R=5: {circle_area(5)}")
    print(f"Площадь прямоугольника при ширине = 5, длине = 2: {rectangle_area(5, 2)}")
    print(
        f"Площадь треугольника при высоте = 5, основании = 10: {triangle_area(10, 5)}"
    )
