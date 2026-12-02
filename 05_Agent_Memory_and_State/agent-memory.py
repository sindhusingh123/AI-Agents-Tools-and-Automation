# AI Agent with Short-Term Memory

memory = {}

def ai_agent(name, interest):
    print("Understanding user information...")

    memory["name"] = name
    memory["interest"] = interest

    print("Saving information in memory...")

    print("\nAI Agent Response:")
    print("Hello", memory["name"])
    print("Your interest is", memory["interest"])

    print("\nStored Memory:", memory)

ai_agent("Sindhu", "Artificial Intelligence")
