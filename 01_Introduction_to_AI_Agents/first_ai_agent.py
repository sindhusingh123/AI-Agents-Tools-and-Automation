# My First Simple AI Agent

def calculator_tool():
    return 10 + 20

def ai_agent(task):
    print("Understanding the task...")

    if task == "calculate":
        print("Deciding action...")
        
        print("Using calculator tool...")
        result = calculator_tool()

        print("Processing result...")
        print("AI Agent Response: The answer is", result)

    else:
        print("AI Agent Response: I cannot perform this task yet.")

# Run the AI Agent
ai_agent("calculate")
