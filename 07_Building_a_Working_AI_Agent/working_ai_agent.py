# Smart AI Task Assistant
# Final AI Agent Internship Project

def calculator_tool(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b != 0:
            return a / b
        return "Cannot divide by zero"

def ai_agent(task):

    print("\nAI AGENT STARTED")
    print("----------------------")

    print("1. Understanding the task...")

    print("2. Deciding the action...")

    # Select the required tool
    if task == "addition":
        print("3. Selecting calculator tool...")

        result = calculator_tool(25, 15, "add")

        print("4. Processing result...")

        print("5. AI Agent Response:", result)

    elif task == "multiplication":
        print("3. Selecting calculator tool...")

        result = calculator_tool(5, 4, "multiply")

        print("4. Processing result...")

        print("5. AI Agent Response:", result)

    else:
        print("Task not supported.")

    print("----------------------")
    print("AI AGENT COMPLETED")

# Run the AI Agent
ai_agent("addition")
ai_agent("multiplication")
