def sum_digits(n: int) -> int:
    """Сумма цифр числа."""
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


def reverse_string(s: str) -> str:
    """Рекурсивно переворачивает строку"""
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


def is_palindrome(s: str) -> bool:
    """Проверка палиндрома"""
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


def binary_search(
    arr: list[int],
    target: int,
    low: int = 0,
    high=None,
) -> int:
    """Бинарный поиск"""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    return binary_search(arr, target, low, mid - 1)


print("Сумма цифр 12345:", sum_digits(12345))
print("Переворот 'Python':", reverse_string("Python"))
print("Палиндром 'racecar':", is_palindrome("racecar"))
print("Поиск 3 в [1, 2, 3, 4, 5]:", binary_search([1, 2, 3, 4, 5], 3))
