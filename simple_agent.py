import logging
from typing import Optional

class SimpleHelloWorldAgent:
    """
    Примитивный AI-агент с базовой логикой реагирования.
    
    Теоретические принципы:
    - Детерминированная модель поведения
    - Простой цикл восприятие-reasoning-действие
    """
    
    def __init__(self, name: str = "SimpleAgent"):
        """
        Инициализация агента с базовой конфигурацией.
        
        @param name: Уникальный идентификатор агента
        """
        self.name = name
        self.interactions_count = 0
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def perceive(self, message: str) -> bool:
        """
        Сенсорный метод восприятия входящего сообщения.
        
        @param message: Входное текстовое сообщение
        @return: Результат валидации сообщения
        """
        return isinstance(message, str) and len(message.strip()) > 0
    
    def reason(self, message: str) -> Optional[str]:
        """
        Логический вывод и принятие решения на основе входного сообщения.
        
        @param message: Входное сообщение для анализа
        @return: Сгенерированный ответ агента
        """
        message = message.lower().strip()
        
        if message in ["привет", "hello", "hi"]:
            return f"Привет! Я {self.name}. Чем могу помочь?"
        
        if message in ["пока", "bye", "goodbye"]:
            return "До свидания! Было приятно пообщаться."
        
        if "?" in message:
            return "Извините, я пока не умею отвечать на вопросы."
        
        return "Я не совсем понял ваше сообщение."
    
    def act(self, response: Optional[str]) -> None:
        """
        Выполнение действия - вывод ответа и логирование взаимодействия.
        
        @param response: Ответ агента для вывода
        """
        if response:
            self.interactions_count += 1
            self.logger.info(f"[Взаимодействие #{self.interactions_count}] {response}")
    
    def run(self, message: str) -> None:
        """
        Основной цикл агента: восприятие-reasoning-действие.
        
        @param message: Входное сообщение для обработки
        """
        if self.perceive(message):
            response = self.reason(message)
            self.act(response)

def main():
    """Точка входа для демонстрации работы агента."""
    agent = SimpleHelloWorldAgent("CyberMind")
    
    # Демонстрационные взаимодействия
    interactions = [
        "Привет",
        "Как дела?",
        "Что ты умеешь?",
        "Пока"
    ]
    
    for interaction in interactions:
        agent.run(interaction)

if __name__ == "__main__":
    main() 