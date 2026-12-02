# Chatbot vs AI Agent

# Simple Chatbot
def chatbot():
    print("CHATBOT")
    print("Hello! How can I help you?")
    print("I can answer basic questions.")

# Simple AI Agent
def ai_agent(task):
    print("\nAI AGENT")
    print("Understanding the task...")

    if task == "addition":
        print("Deciding to use calculator tool...")
        result = 15 + 25
        print("Processing result...")
        print("The answer is:", result)

# Execute both
chatbot()
ai_agent("addition")
