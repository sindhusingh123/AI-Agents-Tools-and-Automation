# AI Agent Safety Example

def ai_agent(user_input):

    print("Checking user input...")

    if not user_input.strip():
        print("Safety Alert: Empty input is not allowed.")

    elif len(user_input) > 100:
        print("Safety Alert: Input is too long.")

    else:
        print("Input accepted.")
        print("AI Agent Response:", user_input)

# Test the AI Agent
ai_agent("Explain Artificial Intelligence")
