from langchain_ollama import ChatOllama

from .tools import calculator


# Initialize the LLM
llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0
)

# Register available tools with the LLM
tools = [calculator]

llm_with_tools = llm.bind_tools(tools)


def call_model(state):
    response = llm_with_tools.invoke(state["messages"])

    print("\n--- MODEL RESPONSE ---")
    print(response)
    print("\n--- TOOL CALLS ---")
    print(response.tool_calls)

    return {
        "messages": [response]
    }