import sys
import os
from agent import AIAgent

def test_groq_agent():
    print("Initializing AIAgent with Groq...")
    try:
        agent = AIAgent()
    except Exception as e:
        print(f"Error initializing agent: {e}")
        return

    test_queries = [
        "Add a task to buy groceries",
        "List my tasks",
        "Remember that my favorite fruit is Mango",
        "What is my favorite fruit?"
    ]

    for query in test_queries:
        print(f"\nUser: {query}")
        response = agent.process_input(query)
        print(f"Agent: {response}")

if __name__ == "__main__":
    test_groq_agent()
