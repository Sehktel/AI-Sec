import math
from typing import Union, List

class AdvancedCalculator:
    """
    Расширенный калькулятор с дополнительными математическими операциями.
    
    Новые возможности:
    - Тригонометрические функции
    - Работа со списками
    - Статистические операции
    - Обработка сложных математических случаев
    """
    
    def add(self, a: Union[float, List[float]], b: Union[float, List[float]] = None) -> Union[float, List[float]]:
        """
        Сложение с поддержкой скалярных и векторных операций.
        
        @param a: Первый операнд (число или список)
        @param b: Второй операнд (число или список)
        @return: Результат сложения
        """
        if isinstance(a, list) and b is None:
            return sum(a)
        
        if isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                raise ValueError("Списки должны иметь одинаковую длину")
            return [x + y for x, y in zip(a, b)]
        
        return float(a) + float(b)
    
    def subtract(self, a: Union[float, List[float]], b: Union[float, List[float]]) -> Union[float, List[float]]:
        """
        Вычитание с поддержкой скалярных и векторных операций.
        
        @param a: Уменьшаемое (число или список)
        @param b: Вычитаемое (число или список)
        @return: Результат вычитания
        """
        if isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                raise ValueError("Списки должны иметь одинаковую длину")
            return [x - y for x, y in zip(a, b)]
        
        return float(a) - float(b)
    
    def multiply(self, a: Union[float, List[float]], b: Union[float, List[float]]) -> Union[float, List[float]]:
        """
        Умножение с поддержкой скалярных и векторных операций.
        
        @param a: Первый операнд (число или список)
        @param b: Второй операнд (число или список)
        @return: Результат умножения
        """
        if isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                raise ValueError("Списки должны иметь одинаковую длину")
            return [x * y for x, y in zip(a, b)]
        
        if isinstance(a, list):
            return [x * float(b) for x in a]
        
        if isinstance(b, list):
            return [float(a) * x for x in b]
        
        return float(a) * float(b)
    
    def divide(self, a: Union[float, List[float]], b: Union[float, List[float]]) -> Union[float, List[float]]:
        """
        Деление с расширенной обработкой ошибок.
        
        @param a: Делимое (число или список)
        @param b: Делитель (число или список)
        @return: Результат деления
        @raises ZeroDivisionError: При делении на ноль
        @raises ValueError: При несоответствии размерностей
        """
        if isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                raise ValueError("Списки должны иметь одинаковую длину")
            return [self._safe_divide(x, y) for x, y in zip(a, b)]
        
        return self._safe_divide(a, b)
    
    def _safe_divide(self, a: float, b: float) -> float:
        """
        Безопасное деление с обработкой особых случаев.
        
        @param a: Делимое
        @param b: Делитель
        @return: Результат деления
        """
        if float(b) == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return float(a) / float(b)
    
    def power(self, base: Union[float, List[float]], exponent: Union[float, List[float]]) -> Union[float, List[float]]:
        """
        Возведение в степень с расширенной логикой.
        
        @param base: Основание (число или список)
        @param exponent: Показатель степени (число или список)
        @return: Результат возведения в степень
        """
        if isinstance(base, list) and isinstance(exponent, list):
            if len(base) != len(exponent):
                raise ValueError("Списки должны иметь одинаковую длину")
            return [self._safe_power(x, y) for x, y in zip(base, exponent)]
        
        return self._safe_power(base, exponent)
    
    def _safe_power(self, base: float, exponent: float) -> float:
        """
        Безопасное возведение в степень.
        
        @param base: Основание
        @param exponent: Показатель степени
        @return: Результат возведения в степень
        """
        base, exponent = float(base), float(exponent)
        
        if base == 0 and exponent < 0:
            raise ValueError("Недопустимая операция: 0 в отрицательной степени")
        
        return base ** exponent
    
    def trigonometric(self, angle: float, mode: str = 'sin') -> float:
        """
        Тригонометрические функции с расширенной обработкой.
        
        @param angle: Угол в радианах
        @param mode: Режим (sin, cos, tan)
        @return: Результат тригонометрической функции
        """
        angle = float(angle)
        
        if mode == 'sin':
            return math.sin(angle)
        elif mode == 'cos':
            return math.cos(angle)
        elif mode == 'tan':
            if math.isclose(math.cos(angle), 0):
                raise ValueError("Тангенс не определен для данного угла")
            return math.tan(angle)
        else:
            raise ValueError("Неподдерживаемый режим тригонометрической функции") 