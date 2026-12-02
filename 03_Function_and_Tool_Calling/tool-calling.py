# Simple Tool Calling Example

def calculator_tool(a, b):
    return a + b

def ai_agent(task, a, b):
    print("Understanding task:", task)

    if task == "addition":
        print("Selecting calculator tool...")

        result = calculator_tool(a, b)

        print("Processing result...")
        print("Final Answer:", result)

ai_agent("addition", 25, 15)
