import random
import math
import logging
from typing import List, Tuple, Any, Callable, Union

from simple_calculator import SimpleCalculator
from advanced_calculator import AdvancedCalculator

class FuzzingAIAgent:
    """
    AI-агент для интеллектуального фаззинг-тестирования.
    
    Ключевые концепции:
    - Адаптивная генерация тестовых сценариев
    - Машинное обучение для оптимизации тестирования
    - Самоулучшающийся механизм поиска уязвимостей
    """
    
    def __init__(self, 
                 simple_calculator: SimpleCalculator, 
                 advanced_calculator: AdvancedCalculator,
                 learning_rates: dict = None):
        """
        Инициализация AI-агента с двумя калькуляторами.
        
        @param simple_calculator: Простой калькулятор
        @param advanced_calculator: Расширенный калькулятор
        @param learning_rates: Коэффициенты обучения
        """
        self.simple_calculator = simple_calculator
        self.advanced_calculator = advanced_calculator
        
        # Параметры обучения
        self.learning_rates = learning_rates or {
            'random': 0.1,     # Консервативный
            'edge': 0.2,        # Более агрессивный
            'extreme': 0.05,    # Очень осторожный
            'mathematical': 0.3 # Максимально адаптивный
        }
        
        # История уязвимостей
        self.vulnerability_history: List[Tuple[str, Any, Any, str]] = []
        
        # Настройка логирования
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def adaptive_test_case_generation(self, is_advanced: bool = False) -> List[Tuple[Any, ...]]:
        """
        Адаптивная генерация тестовых случаев.
        
        @param is_advanced: Флаг для генерации тестов для расширенного калькулятора
        @return: Список сгенерированных тестовых случаев
        """
        test_cases = []
        
        if not is_advanced:
            # Тесты для простого калькулятора
            scalar_strategies = [
                lambda: (random.uniform(-1000, 1000), random.uniform(-1000, 1000)),
                lambda: (0, random.uniform(-1000, 1000)),
                lambda: (float('inf'), random.uniform(-1000, 1000)),
                lambda: (float('nan'), random.uniform(-1000, 1000))
            ]
            test_cases.extend(random.choice(scalar_strategies)() for _ in range(100))
        else:
            # Тесты для расширенного калькулятора
            scalar_strategies = [
                lambda: (random.uniform(-1000, 1000), random.uniform(-1000, 1000)),
                lambda: ([1, 2, 3], [4, 5, 6]),  # Векторные операции
                lambda: (0, random.uniform(-1000, 1000)),
                lambda: (float('inf'), random.uniform(-1000, 1000))
            ]
            
            trig_strategies = [
                lambda: (math.pi/2, 'sin'),   # Особые углы
                lambda: (math.pi, 'cos'),
                lambda: (math.pi/4, 'tan')
            ]
            
            test_cases.extend(random.choice(scalar_strategies)() for _ in range(100))
            test_cases.extend(random.choice(trig_strategies)() for _ in range(20))
        
        return test_cases
    
    def intelligent_test_method(self, 
                                method: Callable, 
                                method_name: str, 
                                is_advanced: bool = False):
        """
        Интеллектуальное тестирование метода.
        
        @param method: Метод для тестирования
        @param method_name: Имя тестируемого метода
        @param is_advanced: Флаг для расширенного калькулятора
        """
        test_cases = self.adaptive_test_case_generation(is_advanced)
        
        for *args, in test_cases:
            try:
                result = method(*args)
                self._analyze_result(method_name, args, result, is_advanced)
            
            except Exception as e:
                vulnerability = (method_name, args, str(e), "advanced" if is_advanced else "simple")
                self.vulnerability_history.append(vulnerability)
                self.logger.warning(f"Уязвимость в {method_name}: {vulnerability}")
                
                # Динамическая адаптация коэффициентов обучения
                self._update_learning_strategy(vulnerability)
    
    def _analyze_result(self, method_name: str, args: Tuple, result: Any, is_advanced: bool):
        """
        Анализ результата с точки зрения машинного обучения.
        
        @param method_name: Имя метода
        @param args: Аргументы метода
        @param result: Результат выполнения
        @param is_advanced: Флаг для расширенного калькулятора
        """
        import math
        
        # Проверка на математические аномалии
        if isinstance(result, (list, float)) and (
            (isinstance(result, list) and any(math.isnan(x) or math.isinf(x) for x in result)) or
            (isinstance(result, float) and (math.isnan(result) or math.isinf(result)))
        ):
            self.logger.info(f"Обнаружена математическая аномалия в {method_name}")
            
            # Корректировка весов стратегий
            self.learning_rates['mathematical'] *= 1.2
    
    def _update_learning_strategy(self, vulnerability):
        """
        Обновление коэффициентов обучения с учетом найденных уязвимостей.
        
        @param vulnerability: Информация об обнаруженной уязвимости
        """
        method_name, args, error, calculator_type = vulnerability
        
        # Адаптация коэффициентов в зависимости от типа ошибки
        if "ZeroDivisionError" in error:
            self.learning_rates['edge'] *= 1.5
        
        if "OverflowError" in error:
            self.learning_rates['extreme'] *= 1.5
        
        if "ValueError" in error:
            self.learning_rates['mathematical'] *= 1.5
        
        # Нормализация коэффициентов
        total = sum(self.learning_rates.values())
        for key in self.learning_rates:
            self.learning_rates[key] /= total
    
    def run_intelligent_fuzzing(self):
        """
        Запуск интеллектуального фаззинг-тестирования для обоих калькуляторов.
        """
        # Тестирование простого калькулятора
        simple_methods = [
            (self.simple_calculator.add, "add"),
            (self.simple_calculator.subtract, "subtract"),
            (self.simple_calculator.multiply, "multiply"),
            (self.simple_calculator.divide, "divide"),
            (self.simple_calculator.power, "power")
        ]
        
        # Тестирование расширенного калькулятора
        advanced_methods = [
            (self.advanced_calculator.add, "add"),
            (self.advanced_calculator.subtract, "subtract"),
            (self.advanced_calculator.multiply, "multiply"),
            (self.advanced_calculator.divide, "divide"),
            (self.advanced_calculator.power, "power"),
            (self.advanced_calculator.trigonometric, "trigonometric")
        ]
        
        # Тестирование простого калькулятора
        for method, name in simple_methods:
            self.intelligent_test_method(method, name, is_advanced=False)
        
        # Тестирование расширенного калькулятора
        for method, name in advanced_methods:
            self.intelligent_test_method(method, name, is_advanced=True)
    
    def generate_fuzzing_report(self):
        """
        Генерация интеллектуального отчета о тестировании.
        """
        print("\n🤖 AI Fuzzing Intelligence Report 🕵️‍♀️")
        print("=" * 50)
        
        # Визуализация стратегий
        print("\n📊 Стратегии тестирования:")
        for strategy, weight in self.learning_rates.items():
            print(f"{strategy.capitalize()} Strategy: {weight * 100:.2f}%")
        
        print("\n🔍 Результаты тестирования:")
        if not self.vulnerability_history:
            print("✅ Уязвимостей не обнаружено! Система безопасна.")
        else:
            print(f"⚠️  Найдено уязвимостей: {len(self.vulnerability_history)}")
            
            # Группировка уязвимостей по калькуляторам и методам
            vulnerabilities_by_type = {}
            for vuln in self.vulnerability_history:
                method, args, error, calculator_type = vuln
                if calculator_type not in vulnerabilities_by_type:
                    vulnerabilities_by_type[calculator_type] = {}
                
                if method not in vulnerabilities_by_type[calculator_type]:
                    vulnerabilities_by_type[calculator_type][method] = []
                
                vulnerabilities_by_type[calculator_type][method].append(vuln)
            
            for calc_type, methods in vulnerabilities_by_type.items():
                print(f"\n🚨 Калькулятор: {calc_type.capitalize()}")
                for method, vulns in methods.items():
                    print(f"   Метод '{method}': {len(vulns)} уязвимостей")
                    for vuln in vulns:
                        print(f"     • Входные данные: {vuln[1]}")
                        print(f"       Описание: {vuln[2]}")
        
        print("\n🧠 Аналитика:")
        print(f"Коэффициенты обучения: {self.learning_rates}")
        
        print("\n" + "=" * 50)

def main():
    """Точка входа для AI Fuzzing Agent с двумя калькуляторами"""
    simple_calculator = SimpleCalculator()
    advanced_calculator = AdvancedCalculator()
    
    ai_fuzzer = FuzzingAIAgent(simple_calculator, advanced_calculator)
    ai_fuzzer.run_intelligent_fuzzing()
    ai_fuzzer.generate_fuzzing_report()

if __name__ == "__main__":
    main() 