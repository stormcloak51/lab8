"""Модуль для работы с массивами"""


def linear_search(arr: list[int], target: int) -> int:
    """Ищет индекс первого вхождения элемента, или возвращает
    -1"""

    for idx, val in enumerate(arr):
        if val == target:
            return idx
    return -1


def sort_array(arr: list[int]) -> list[int]:
    """Сортирует массив по возрастанию (сортировка
    пузырьком)"""

    result = list(arr)
    n = len(result)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result


def filter_even(arr: list[int]) -> list[int]:
    """Фильтрует и возвращает только чётные элементы массива"""
    return [x for x in arr if x % 2 == 0]
