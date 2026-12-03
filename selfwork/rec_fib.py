from functools import lru_cache


@lru_cache(maxsize=None)
def fib_lru(n: int) -> int:
    """Вычисляет n-е число Фибоначчи с использованием декоратора @lru_cache"""
    if n <= 1:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)


def fib_dict(n: int, memo=None) -> int:
    """Вычисляет n-е число Фибоначчи с кэшированием в словаре"""
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_dict(n - 1, memo) + fib_dict(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    n = 35
    print(f"fib_lru({n}) = {fib_lru(n)}")
    print(f"fib_dict({n}) = {fib_dict(n)}")
