"""
Реализация бинарного поиска

Бинарный поиск - алгоритм поиска элемента в отсортированном массиве
путем деления массива пополам на каждой итерации.
"""


def binary_search(arr, target):
    """
    Бинарный поиск элемента в отсортированном массиве
    
    Args:
        arr: отсортированный массив целых чисел
        target: число для поиска
    
    Returns:
        int: индекс элемента в массиве или -1, если элемент не найден
    """
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        # Вычисляем индекс среднего элемента
        mid = (left + right) // 2
        
        # Если средний элемент равен искомому - возвращаем его индекс
        if arr[mid] == target:
            return mid
        
        # Если средний элемент больше искомого - ищем в левой половине
        elif arr[mid] > target:
            right = mid - 1
        
        # Если средний элемент меньше искомого - ищем в правой половине
        else:
            left = mid + 1
    
    # Элемент не найден
    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    """
    Рекурсивная реализация бинарного поиска
    
    Args:
        arr: отсортированный массив целых чисел
        target: число для поиска
        left: левая граница поиска (по умолчанию 0)
        right: правая граница поиска (по умолчанию len(arr) - 1)
    
    Returns:
        int: индекс элемента в массиве или -1, если элемент не найден
    """
    if right is None:
        right = len(arr) - 1
    
    # Базовый случай: границы пересеклись
    if left > right:
        return -1
    
    # Вычисляем индекс среднего элемента
    mid = (left + right) // 2
    
    # Если средний элемент равен искомому - возвращаем его индекс
    if arr[mid] == target:
        return mid
    
    # Если средний элемент больше искомого - ищем в левой половине
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    
    # Если средний элемент меньше искомого - ищем в правой половине
    else:
        return binary_search_recursive(arr, target, mid + 1, right)


if __name__ == "__main__":
    # Пример использования
    arr = [1, 3, 4, 6, 7, 8, 10, 13, 14]
    
    print("Массив:", arr)
    print()
    
    # Тест 1: Поиск существующего элемента
    target = 4
    result = binary_search(arr, target)
    print(f"Поиск {target}: индекс {result}")
    if result != -1:
        print(f"  Элемент найден на позиции {result}: arr[{result}] = {arr[result]}")
    else:
        print("  Элемент не найден")
    
    # Тест 2: Поиск несуществующего элемента
    target = 5
    result = binary_search(arr, target)
    print(f"\nПоиск {target}: индекс {result}")
    if result != -1:
        print(f"  Элемент найден на позиции {result}: arr[{result}] = {arr[result]}")
    else:
        print("  Элемент не найден")
    
    # Тест 3: Поиск первого элемента
    target = 1
    result = binary_search(arr, target)
    print(f"\nПоиск {target}: индекс {result}")
    
    # Тест 4: Поиск последнего элемента
    target = 14
    result = binary_search(arr, target)
    print(f"\nПоиск {target}: индекс {result}")
    
    # Тест 5: Рекурсивная версия
    print("\n--- Рекурсивная версия ---")
    target = 7
    result = binary_search_recursive(arr, target)
    print(f"Поиск {target}: индекс {result}")

