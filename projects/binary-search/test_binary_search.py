"""
Тесты для бинарного поиска
"""

import unittest
from binary_search import binary_search, binary_search_recursive


class TestBinarySearch(unittest.TestCase):
    """Тесты для функции binary_search"""
    
    def setUp(self):
        """Подготовка тестовых данных"""
        self.sorted_array = [1, 3, 4, 6, 7, 8, 10, 13, 14]
    
    def test_find_existing_element_middle(self):
        """Тест поиска существующего элемента в середине"""
        result = binary_search(self.sorted_array, 7)
        self.assertEqual(result, 4)
        self.assertEqual(self.sorted_array[result], 7)
    
    def test_find_existing_element_left(self):
        """Тест поиска существующего элемента слева"""
        result = binary_search(self.sorted_array, 4)
        self.assertEqual(result, 2)
        self.assertEqual(self.sorted_array[result], 4)
    
    def test_find_existing_element_right(self):
        """Тест поиска существующего элемента справа"""
        result = binary_search(self.sorted_array, 13)
        self.assertEqual(result, 7)
        self.assertEqual(self.sorted_array[result], 13)
    
    def test_find_first_element(self):
        """Тест поиска первого элемента"""
        result = binary_search(self.sorted_array, 1)
        self.assertEqual(result, 0)
        self.assertEqual(self.sorted_array[result], 1)
    
    def test_find_last_element(self):
        """Тест поиска последнего элемента"""
        result = binary_search(self.sorted_array, 14)
        self.assertEqual(result, 8)
        self.assertEqual(self.sorted_array[result], 14)
    
    def test_find_nonexistent_element(self):
        """Тест поиска несуществующего элемента"""
        result = binary_search(self.sorted_array, 5)
        self.assertEqual(result, -1)
    
    def test_find_nonexistent_element_smaller(self):
        """Тест поиска элемента меньше минимального"""
        result = binary_search(self.sorted_array, 0)
        self.assertEqual(result, -1)
    
    def test_find_nonexistent_element_larger(self):
        """Тест поиска элемента больше максимального"""
        result = binary_search(self.sorted_array, 20)
        self.assertEqual(result, -1)
    
    def test_empty_array(self):
        """Тест поиска в пустом массиве"""
        result = binary_search([], 5)
        self.assertEqual(result, -1)
    
    def test_single_element_found(self):
        """Тест поиска в массиве из одного элемента (найден)"""
        result = binary_search([5], 5)
        self.assertEqual(result, 0)
    
    def test_single_element_not_found(self):
        """Тест поиска в массиве из одного элемента (не найден)"""
        result = binary_search([5], 3)
        self.assertEqual(result, -1)


class TestBinarySearchRecursive(unittest.TestCase):
    """Тесты для рекурсивной функции binary_search_recursive"""
    
    def setUp(self):
        """Подготовка тестовых данных"""
        self.sorted_array = [1, 3, 4, 6, 7, 8, 10, 13, 14]
    
    def test_find_existing_element(self):
        """Тест поиска существующего элемента"""
        result = binary_search_recursive(self.sorted_array, 7)
        self.assertEqual(result, 4)
    
    def test_find_nonexistent_element(self):
        """Тест поиска несуществующего элемента"""
        result = binary_search_recursive(self.sorted_array, 5)
        self.assertEqual(result, -1)
    
    def test_empty_array(self):
        """Тест поиска в пустом массиве"""
        result = binary_search_recursive([], 5)
        self.assertEqual(result, -1)


if __name__ == "__main__":
    unittest.main()

