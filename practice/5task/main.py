from array_utils import filter_even, sort_array, linear_search


numbers = [135, 1, 8, 222, 7, -5, 4]
print("Исходный массив:", numbers)
print("Индекс элемента 1:", linear_search(numbers, 1))
print("Отсортированный массив:", sort_array(numbers))
print("Только чётные элементы:", filter_even(numbers))
