import random
import logging
from typing import List, Tuple, Any, Callable

from simple_calculator import SimpleCalculator
from fuzzing_test import FuzzTester

class FuzzingAIAgent:
    """
    AI-агент для интеллектуального фаззинг-тестирования.
    
    Ключевые концепции:
    - Адаптивная генерация тестовых сценариев
    - Машинное обучение для оптимизации тестирования
    - Самоулучшающийся механизм поиска уязвимостей
    """
    
    def __init__(self, calculator: SimpleCalculator):
        """
        Инициализация AI-агента для фаззинг-тестирования.
        
        @param calculator: Экземпляр калькулятора для тестирования
        """
        self.calculator = calculator
        self.fuzzer = FuzzTester(calculator)
        
        # Параметры обучения
        self.learning_rate = 0.1
        self.exploration_rate = 0.2
        
        # Базы знаний
        self.vulnerability_history: List[Tuple[str, Any, Any, str]] = []
        self.test_strategy_weights = {
            "random": 0.3,
            "edge": 0.3,
            "extreme": 0.2,
            "mathematical": 0.2
        }
        
        # Настройка логирования
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def adaptive_test_case_generation(self) -> List[Tuple[float, float]]:
        """
        Адаптивная генерация тестовых случаев с учетом предыдущих результатов.
        
        @return: Список сгенерированных тестовых случаев
        """
        test_cases = []
        strategies_map = {
            "random_cases": self._generate_random_cases,
            "edge_cases": self._generate_edge_cases,
            "extreme_cases": self._generate_extreme_cases,
            "mathematical_anomalies": self._generate_mathematical_anomalies
        }
        
        # Выбор стратегий на основе весов
        for strategy_name, strategy_func in strategies_map.items():
            if random.random() < self.test_strategy_weights[strategy_name.split('_')[0]]:
                test_cases.extend(strategy_func())
        
        return test_cases
    
    def _generate_random_cases(self, num_cases: int = 500) -> List[Tuple[float, float]]:
        """Генерация случайных тестовых случаев"""
        return [(random.uniform(-1e6, 1e6), random.uniform(-1e6, 1e6)) 
                for _ in range(num_cases)]
    
    def _generate_edge_cases(self, num_cases: int = 100) -> List[Tuple[float, float]]:
        """Генерация краевых случаев"""
        return [
            (0, 0), (1, 0), (0, 1),
            (float('inf'), float('inf')),
            (float('nan'), float('nan')),
            (-1, -1)
        ]
    
    def _generate_extreme_cases(self, num_cases: int = 50) -> List[Tuple[float, float]]:
        """Генерация экстремальных математических случаев"""
        import sys
        return [
            (sys.float_info.max, sys.float_info.max),
            (sys.float_info.min, sys.float_info.min),
            (1e308, 1e308),
            (-1e308, -1e308)
        ]
    
    def _generate_mathematical_anomalies(self, num_cases: int = 50) -> List[Tuple[float, float]]:
        """Генерация математически аномальных случаев"""
        return [
            (float('inf'), 0),
            (0, float('inf')),
            (float('nan'), 1),
            (1, float('nan'))
        ]
    
    def intelligent_test_method(self, method: Callable, method_name: str):
        """
        Интеллектуальное тестирование метода с адаптивной стратегией.
        
        @param method: Метод для тестирования
        @param method_name: Имя тестируемого метода
        """
        test_cases = self.adaptive_test_case_generation()
        
        for a, b in test_cases:
            try:
                result = method(a, b)
                
                # Анализ результата с точки зрения машинного обучения
                self._analyze_result(method_name, a, b, result)
            
            except Exception as e:
                # Регистрация уязвимостей
                vulnerability = (method_name, a, b, str(e))
                self.vulnerability_history.append(vulnerability)
                self.logger.warning(f"Уязвимость в {method_name}: {vulnerability}")
                
                # Адаптация стратегий тестирования
                self._update_learning_strategy(vulnerability)
    
    def _analyze_result(self, method_name: str, a: float, b: float, result: float):
        """
        Анализ результата с точки зрения машинного обучения.
        
        @param method_name: Имя метода
        @param a: Первый операнд
        @param b: Второй операнд
        @param result: Результат выполнения
        """
        import math
        
        # Проверка на математические аномалии
        if math.isnan(result) or math.isinf(result):
            self.logger.info(f"Обнаружена математическая аномалия в {method_name}")
            
            # Корректировка весов стратегий
            self.test_strategy_weights['mathematical'] += self.learning_rate
    
    def _update_learning_strategy(self, vulnerability: Tuple[str, Any, Any, str]):
        """
        Обновление стратегий тестирования на основе найденных уязвимостей.
        
        @param vulnerability: Информация об обнаруженной уязвимости
        """
        method_name, a, b, error = vulnerability
        
        # Динамическая адаптация стратегий
        if "ZeroDivisionError" in error:
            self.test_strategy_weights['edge'] += self.learning_rate
        
        if "OverflowError" in error:
            self.test_strategy_weights['extreme'] += self.learning_rate
        
        # Нормализация весов
        total_weight = sum(self.test_strategy_weights.values())
        for key in self.test_strategy_weights:
            self.test_strategy_weights[key] /= total_weight
    
    def run_intelligent_fuzzing(self):
        """
        Запуск интеллектуального фаззинг-тестирования.
        """
        methods_to_test = [
            (self.calculator.add, "add"),
            (self.calculator.subtract, "subtract"),
            (self.calculator.multiply, "multiply"),
            (self.calculator.divide, "divide"),
            (self.calculator.power, "power")
        ]
        
        for method, name in methods_to_test:
            self.intelligent_test_method(method, name)
    
    def generate_fuzzing_report(self):
        """
        Генерация интеллектуального отчета о тестировании.
        """
        print("\n🤖 AI Fuzzing Intelligence Report 🕵️‍♀️")
        print("=" * 50)
        
        # Визуализация стратегий
        print("\n📊 Стратегии тестирования:")
        for strategy, weight in self.test_strategy_weights.items():
            print(f"{strategy.capitalize()} Strategy: {weight * 100:.2f}%")
        
        print("\n🔍 Результаты тестирования:")
        if not self.vulnerability_history:
            print("✅ Уязвимостей не обнаружено! Система безопасна.")
        else:
            print(f"⚠️  Найдено уязвимостей: {len(self.vulnerability_history)}")
            
            # Группировка уязвимостей по методам
            vulnerabilities_by_method = {}
            for vuln in self.vulnerability_history:
                method = vuln[0]
                if method not in vulnerabilities_by_method:
                    vulnerabilities_by_method[method] = []
                vulnerabilities_by_method[method].append(vuln)
            
            for method, vulns in vulnerabilities_by_method.items():
                print(f"\n🚨 Метод '{method}': {len(vulns)} уязвимостей")
                for vuln in vulns:
                    print(f"   • Входные данные: {vuln[1], vuln[2]}")
                    print(f"     Описание: {vuln[3]}")
        
        print("\n🧠 Аналитика:")
        total_tests = sum(len(strategy()) for strategy in [
            self._generate_random_cases, 
            self._generate_edge_cases, 
            self._generate_extreme_cases, 
            self._generate_mathematical_anomalies
        ])
        print(f"Всего сгенерировано тестовых случаев: {total_tests}")
        print(f"Коэффициент обучения: {self.learning_rate}")
        
        print("\n" + "=" * 50)

def main():
    """Точка входа для AI Fuzzing Agent"""
    calculator = SimpleCalculator()
    ai_fuzzer = FuzzingAIAgent(calculator)
    ai_fuzzer.run_intelligent_fuzzing()
    ai_fuzzer.generate_fuzzing_report()

if __name__ == "__main__":
    main() 