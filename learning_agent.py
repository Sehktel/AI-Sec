import random
import logging
from typing import Dict, List, Optional

class LearningHelloWorldAgent:
    """
    Продвинутый AI-агент с элементами адаптивного обучения.
    
    Теоретические концепции:
    - Вероятностная модель принятия решений
    - Динамическое расширение базы знаний
    - Стохастическое поведение
    """
    
    def __init__(self, name: str = "LearningAgent"):
        """
        Инициализация агента с расширенной конфигурацией.
        
        @param name: Уникальный идентификатор агента
        """
        self.name = name
        self.knowledge_base: Dict[str, List[str]] = {
            "greetings": ["привет", "hello", "hi", "здравствуйте"],
            "farewell": ["пока", "bye", "goodbye", "до свидания"],
            "unknown": []
        }
        self.learning_rate: float = 0.2
        self.interactions_count: int = 0
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def perceive(self, message: str) -> bool:
        """
        Расширенный метод восприятия с вероятностной оценкой.
        
        @param message: Входное текстовое сообщение
        @return: Результат валидации сообщения
        """
        return isinstance(message, str) and len(message.strip()) > 0
    
    def reason(self, message: str) -> Optional[str]:
        """
        Reasoning с элементами случайности и обучения.
        
        @param message: Входное сообщение для анализа
        @return: Сгенерированный ответ агента
        """
        message = message.lower().strip()
        
        # Обработка приветствий
        if any(greeting in message for greeting in self.knowledge_base["greetings"]):
            return f"Привет! Я {self.name}. Чем могу помочь?"
        
        # Обработка прощаний
        if any(farewell in message for farewell in self.knowledge_base["farewell"]):
            return "До свидания! Было приятно пообщаться."
        
        # Механизм случайного обучения
        if random.random() < self.learning_rate:
            self.knowledge_base["unknown"].append(message)
            return "Интересно! Я запомнил это сообщение."
        
        # Обработка вопросов
        if "?" in message:
            return "Извините, я пока не умею отвечать на вопросы."
        
        return "Я не совсем понял ваше сообщение."
    
    def act(self, response: Optional[str]) -> None:
        """
        Выполнение действия с расширенным логированием.
        
        @param response: Ответ агента для вывода
        """
        if response:
            self.interactions_count += 1
            self.logger.info(f"[Взаимодействие #{self.interactions_count}] {response}")
            
            # Демонстрация обучения
            if self.interactions_count % 5 == 0:
                self.logger.info(f"📚 Накоплено неизвестных сообщений: {len(self.knowledge_base['unknown'])}")
    
    def run(self, message: str) -> None:
        """
        Основной цикл агента с вероятностным поведением.
        
        @param message: Входное сообщение для обработки
        """
        if self.perceive(message):
            response = self.reason(message)
            self.act(response)

def main():
    """Точка входа для демонстрации работы обучающегося агента."""
    agent = LearningHelloWorldAgent("IntelliMind")
    
    # Демонстрационные взаимодействия
    interactions = [
        "Привет",
        "Как дела?",
        "Что ты умеешь?",
        "Случайная фраза",
        "Пока"
    ]
    
    for interaction in interactions:
        agent.run(interaction)

if __name__ == "__main__":
    main() 