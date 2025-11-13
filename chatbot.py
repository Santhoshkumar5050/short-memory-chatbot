# 🎯 Short-Term Memory Chatbot

class ShortMemoryChatbot:
    def __init__(self, memory_limit=3):
        # This is the chatbot's short memory (a list)
        self.memory = []
        # This is the maximum number of messages it can remember
        self.memory_limit = memory_limit

    def chat(self, message):
        # Add the new message to memory
        self.memory.append(message)

        # If memory is too full, remove the oldest message
        if len(self.memory) > self.memory_limit:
            self.memory.pop(0)

        # Return what the bot currently remembers
        return f"I remember: {self.memory}"


# 🧠 Run the chatbot
bot = ShortMemoryChatbot()

print("🤖 Hello! I can only remember 3 things you say.")
print("Type 'bye' to exit.\n")

while True:
    msg = input("You: ")
    if msg.lower() == "bye":
        print("🤖 Bot: Goodbye!")
        break
    print("🤖 Bot:", bot.chat(msg))
