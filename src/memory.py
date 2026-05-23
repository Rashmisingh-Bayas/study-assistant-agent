class Memory:
    def __init__(self):
        self.conversation = []
    def add_user_message(self, text: str):
        self.conversation.append({"role": "user", "text": text})
    def add_agent_message(self, text: str):
        self.conversation.append({"role": "agent", "text": text})
    def get_history(self):
        return self.conversation
