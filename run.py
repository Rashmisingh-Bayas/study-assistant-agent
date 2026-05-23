#!/usr/bin/env python3
import sys
from src.utils import load_api_key
from src.agent import StudyAssistantAgent

def main():
    print("\n=== Study Assistant Agent ====")
    print("Ask me anything – I can calculate, summarise text, read files, or search.\n")
    try:
        api_key = load_api_key()
    except ValueError as e:
        print(f"Error: {e}")
        print("Please create a .env file with GEMINI_API_KEY=your_key")
        return

    agent = StudyAssistantAgent(api_key)

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue
        print("Agent thinking...")
        response = agent.chat(user_input)
        print(f"Agent: {response}\n")

if __name__ == "__main__":
    main()
