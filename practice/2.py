def factorial(n: int) -> int:
    """Вычисляет факториал числа n рекурсивно."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def factorial_iter(n: int) -> int:
    """Вычисляет факториал итеративно"""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print(factorial(5))
print(factorial_iter(5))
