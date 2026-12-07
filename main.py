
from langgraph_react_agent.graph import build_graph


def main():
    app = build_graph()

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        result = app.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })

        print("\nAgent:", result["messages"][-1].content)


if __name__ == "__main__":
    main()
