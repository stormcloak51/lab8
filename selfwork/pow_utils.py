import time


def power_recursive(base: float, exp: int) -> float:
    """Рекурсивно возводит число base в степень exp."""
    if exp == 0:
        return 1.0
    # если степень отрицательная, возвращаем 1/pow()
    # с противоположной степенью
    if exp < 0:
        return 1.0 / power_recursive(base, -exp)
    return base * power_recursive(base, exp - 1)


def power_iterative(base: float, exp: int) -> float:
    """Итеративно возводит число base в степень exp."""
    if exp < 0:
        base = 1.0 / base
        exp = -exp
    result = 1.0
    for _ in range(exp):
        result *= base
    return result


def benchmark_power(base: float = 2.0, exp: int = 20, runs: int = 10000) -> None:
    """Сравнивает время выполнения рекурсивной, итеративной и встроенной функций."""
    start = time.perf_counter()
    for _ in range(runs):
        power_recursive(base, exp)
    rec_time = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(runs):
        power_iterative(base, exp)
    iter_time = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(runs):
        _ = base**exp
    builtin_time = time.perf_counter() - start

    print(f"Результат {base}^{exp} = {power_recursive(base, exp)}")
    print(f"Рекурсия ({runs} запусков): {rec_time:.6f} сек")
    print(f"Итерация ({runs} запусков): {iter_time:.6f} сек")
    print(f"Оператор ** ({runs} запусков): {builtin_time:.6f} сек")


if __name__ == "__main__":
    benchmark_power()
