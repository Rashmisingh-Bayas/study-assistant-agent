import pytest
from src.tools import CalculatorTool, TextSummariserTool, FileReaderTool, WebSearchTool

def test_calculator():
    tool = CalculatorTool()
    result = tool.execute("2+2")
    assert result == "2+2 = 4"

def test_summariser():
    tool = TextSummariserTool()
    long = "word " * 100
    result = tool.execute(long)
    assert "..." in result

def test_file_reader(tmp_path):
    tool = FileReaderTool()
    f = tmp_path / "test.txt"
    f.write_text("Hello")
    assert "Hello" in tool.execute(str(f))

def test_web_search():
    tool = WebSearchTool()
    result = tool.execute("anything")
    assert "simulated" in result.lower()
