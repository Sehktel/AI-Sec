import random
import math
import sys
from typing import Any, Callable, List, Tuple

from simple_calculator import SimpleCalculator

class FuzzTester:
    """
    Фаззинг-тестер для SimpleCalculator.
    
    Стратегии тестирования:
    - Случайная генерация входных данных
    - Краевые случаи
    - Математические аномалии
    """
    
    def __init__(self, calculator: SimpleCalculator):
        """
        Инициализация фаззинг-тестера.
        
        @param calculator: Экземпляр калькулятора для тестирования
        """
        self.calculator = calculator
        self.vulnerabilities: List[Tuple[str, Any, Any, str]] = []
    
    def generate_test_cases(self, num_cases: int = 1000) -> List[Tuple[float, float]]:
        """
        Генерация тестовых случаев с различными стратегиями.
        
        @param num_cases: Количество генерируемых тестовых случаев
        @return: Список кортежей входных данных
        """
        test_cases = []
        
        # Стратегии генерации:
        strategies = [
            # Случайные числа
            lambda: (random.uniform(-1e6, 1e6), random.uniform(-1e6, 1e6)),
            
            # Краевые случаи
            lambda: (0, 0),
            lambda: (float('inf'), float('inf')),
            lambda: (float('nan'), float('nan')),
            
            # Экстремальные значения
            lambda: (sys.float_info.max, sys.float_info.max),
            lambda: (sys.float_info.min, sys.float_info.min),
            
            # Специфические математические случаи
            lambda: (0, 1),
            lambda: (1, 0),
            lambda: (-1, -1),
        ]
        
        for _ in range(num_cases):
            strategy = random.choice(strategies)
            test_cases.append(strategy())
        
        return test_cases
    
    def test_method(self, method: Callable, method_name: str):
        """
        Тестирование конкретного метода калькулятора.
        
        @param method: Метод для тестирования
        @param method_name: Имя тестируемого метода
        """
        test_cases = self.generate_test_cases()
        
        for a, b in test_cases:
            try:
                result = method(a, b)
                
                # Дополнительные проверки
                if math.isnan(result) or math.isinf(result):
                    self.vulnerabilities.append((
                        method_name, a, b, 
                        f"Аномальный результат: {result}"
                    ))
            
            except ZeroDivisionError:
                # Ожидаемое исключение для деления на ноль
                pass
            
            except ValueError as e:
                # Специфические ошибки
                self.vulnerabilities.append((
                    method_name, a, b, 
                    f"Ошибка значения: {str(e)}"
                ))
            
            except Exception as e:
                # Неожиданные исключения
                self.vulnerabilities.append((
                    method_name, a, b, 
                    f"Неожиданное исключение: {str(e)}"
                ))
    
    def run_fuzzing(self):
        """
        Запуск полного фаззинг-тестирования.
        """
        methods_to_test = [
            (self.calculator.add, "add"),
            (self.calculator.subtract, "subtract"),
            (self.calculator.multiply, "multiply"),
            (self.calculator.divide, "divide"),
            (self.calculator.power, "power")
        ]
        
        for method, name in methods_to_test:
            self.test_method(method, name)
    
    def report_vulnerabilities(self):
        """
        Формирование отчета об уязвимостях.
        """
        print("🐞 Отчет о фаззинг-тестировании:")
        if not self.vulnerabilities:
            print("✅ Уязвимостей не найдено!")
        else:
            print(f"⚠️  Найдено уязвимостей: {len(self.vulnerabilities)}")
            for vuln in self.vulnerabilities:
                print(f"Метод: {vuln[0]}, Входные данные: {vuln[1], vuln[2]}")
                print(f"Описание: {vuln[3]}\n")

def main():
    """Точка входа для фаззинг-теста"""
    calculator = SimpleCalculator()
    fuzzer = FuzzTester(calculator)
    fuzzer.run_fuzzing()
    fuzzer.report_vulnerabilities()

if __name__ == "__main__":
    main() 