from .tools import CalculatorTool, TextSummariserTool, FileReaderTool, WebSearchTool
import re

class StudyAssistantAgent:
    def __init__(self, api_key=None):
        self.tools = [CalculatorTool(), TextSummariserTool(), FileReaderTool(), WebSearchTool()]

    def _execute_tool(self, tool_name: str, args: dict) -> str:
        for tool in self.tools:
            if tool.name == tool_name:
                return tool.execute(**args)
        return f"Tool '{tool_name}' not found."

    def chat(self, user_input: str) -> str:
        lower = user_input.lower()

        # ---------- 1. File reading (must come before calculator) ----------
        if "read file" in lower or "read the file" in lower:
            # Match "read file filename" or "read the file filename"
            match = re.search(r'read\s+(?:the\s+)?file\s+(\S+)', lower)
            if match:
                filepath = match.group(1)
                tool = FileReaderTool()
                return tool.execute(filepath)
            else:
                return "Please provide a filename, e.g., 'read file data/sample.txt'"

        # ---------- 2. Summarise ----------
        if "summarise" in lower or "summarize" in lower:
            # Match "summarise: text" or "summarise text"
            patterns = [r'summarise:\s*(.+)', r'summarize:\s*(.+)', r'summarise\s+(.+)', r'summarize\s+(.+)']
            for pat in patterns:
                match = re.search(pat, user_input, re.IGNORECASE)
                if match:
                    text = match.group(1)
                    tool = TextSummariserTool()
                    return tool.execute(text)
            return "Please provide text to summarise, e.g., 'summarise: your long text here'"

        # ---------- 3. Calculator ----------
        if "calculate" in lower or any(op in lower for op in ["+", "-", "*", "/"]) or "sqrt" in lower:
            # Try to extract a simple expression
            match = re.search(r'(\d+[\+\-\*\/]\d+|\d+\s*[\+\-\*\/]\s*\d+|\sqrt\s*\(?\d+\)?)', user_input)
            if match:
                expr = match.group(0)
                tool = CalculatorTool()
                return tool.execute(expr)
            else:
                return "Please provide a mathematical expression like '2+2' or 'sqrt(16)'."

        # ---------- 4. Weather ----------
        if "weather" in lower:
            tool = WebSearchTool()
            return tool.execute("weather")

        # ---------- 5. Fallback ----------
        return "I am an assistant. Try: 'Calculate 2+2', 'Summarise: your text', 'Read file data/sample.txt', or 'What is the weather?'"
