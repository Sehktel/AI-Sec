import math
from typing import Union, List

class SimpleCalculator:
    """
    Простой калькулятор с базовыми арифметическими операциями.
    
    Потенциальные уязвимости:
    - Деление на ноль
    - Переполнение типов
    - Некорректный ввод
    """
    
    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Вычитание двух чисел"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Умножение двух чисел"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """
        Деление двух чисел с обработкой особых случаев.
        
        @raises ZeroDivisionError: При делении на ноль
        """
        if b == 0:
            raise ZeroDivisionError("Нельзя делить на ноль!")
        return a / b
    
    def power(self, base: float, exponent: float) -> float:
        """
        Возведение в степень с ограничениями.
        
        @raises ValueError: При некорректных входных данных
        """
        if base == 0 and exponent < 0:
            raise ValueError("Недопустимая операция: 0 в отрицательной степени")
        return base ** exponent 