import math
import os

class CalculatorTool:
    name = "calculator"
    def execute(self, expression: str) -> str:
        try:
            allowed = {**math.__dict__, "abs": abs}
            result = eval(expression, {"__builtins__": {}}, allowed)
            return f"{expression} = {result}"
        except Exception as e:
            return f"Calculation error: {e}"
    def get_declaration(self):
        return {
            "name": self.name,
            "description": "Evaluate a mathematical expression",
            "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}
        }

class TextSummariserTool:
    name = "summarise_text"
    def execute(self, text: str) -> str:
        words = text.split()
        if len(words) <= 20:
            return text
        return " ".join(words[:15]) + " ... " + " ".join(words[-5:])
    def get_declaration(self):
        return {"name": self.name, "description": "Shortens long text", "parameters": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}}

class FileReaderTool:
    name = "read_file"
    def execute(self, filepath: str) -> str:
        if not os.path.exists(filepath):
            return f"Error: File '{filepath}' not found."
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read(1000)
                return f"File content:\n{content}"
        except Exception as e:
            return f"Read error: {e}"
    def get_declaration(self):
        return {"name": self.name, "description": "Reads a text file", "parameters": {"type": "object", "properties": {"filepath": {"type": "string"}}, "required": ["filepath"]}}

class WebSearchTool:
    name = "web_search"
    def execute(self, query: str) -> str:
        if "weather" in query.lower():
            return "Weather in Riga: +15°C, cloudy."
        elif "news" in query.lower():
            return "Top news: AI tools are transforming education."
        else:
            return f"Search result for '{query}': Simulated response."
    def get_declaration(self):
        return {"name": self.name, "description": "Simulated web search", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}

