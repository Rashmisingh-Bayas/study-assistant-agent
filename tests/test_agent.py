import pytest
from src.agent import StudyAssistantAgent

def test_agent_calculator():
    agent = StudyAssistantAgent()  # no API key needed
    response = agent.chat("Calculate 2+2")
    assert "2+2 = 4" in response

def test_agent_summarise():
    agent = StudyAssistantAgent()
    response = agent.chat("Summarise: Python is a great language. It is easy to learn.")
    assert "..." in response or len(response) < 50

def test_agent_file_read():
    agent = StudyAssistantAgent()
    response = agent.chat("Read file data/sample.txt")
    # The response should contain the file content or at least mention the file
    assert "sample" in response.lower() or "file content" in response.lower() or "this is a sample file" in response.lower()

def test_agent_weather():
    agent = StudyAssistantAgent()
    response = agent.chat("What is the weather?")
    assert "weather" in response.lower() or "15°C" in response
