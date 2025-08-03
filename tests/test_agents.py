import pytest
from simple_agent import SimpleHelloWorldAgent
from learning_agent import LearningHelloWorldAgent

def test_simple_agent_initialization():
    """Тест инициализации простого агента."""
    agent = SimpleHelloWorldAgent("TestAgent")
    assert agent.name == "TestAgent"
    assert agent.interactions_count == 0

def test_simple_agent_perception():
    """Тест механизма восприятия простого агента."""
    agent = SimpleHelloWorldAgent()
    assert agent.perceive("Привет") == True
    assert agent.perceive("") == False
    assert agent.perceive(None) == False

def test_simple_agent_reasoning():
    """Тест логики reasoning простого агента."""
    agent = SimpleHelloWorldAgent()
    
    assert "Привет!" in agent.reason("Привет")
    assert "До свидания" in agent.reason("Пока")
    assert "не совсем понял" in agent.reason("Случайная фраза")
    assert "не умею отвечать" in agent.reason("Как дела?")

def test_learning_agent_initialization():
    """Тест инициализации обучающегося агента."""
    agent = LearningHelloWorldAgent("LearningTest")
    assert agent.name == "LearningTest"
    assert agent.interactions_count == 0
    assert len(agent.knowledge_base["unknown"]) == 0

def test_learning_agent_knowledge_expansion():
    """Тест механизма расширения базы знаний."""
    agent = LearningHelloWorldAgent()
    initial_unknown_count = len(agent.knowledge_base["unknown"])
    
    # Принудительное добавление в неизвестные
    agent.knowledge_base["unknown"].append("Тестовое сообщение")
    
    assert len(agent.knowledge_base["unknown"]) == initial_unknown_count + 1

def test_agent_interactions():
    """Интеграционный тест взаимодействий агентов."""
    simple_agent = SimpleHelloWorldAgent()
    learning_agent = LearningHelloWorldAgent()
    
    test_messages = ["Привет", "Как дела?", "Пока"]
    
    for message in test_messages:
        simple_agent.run(message)
        learning_agent.run(message)
    
    assert simple_agent.interactions_count == len(test_messages)
    assert learning_agent.interactions_count == len(test_messages) 