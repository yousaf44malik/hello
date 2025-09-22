# hello_graph.py
from langgraph.graph import StateGraph, END
from typing import TypedDict

# Define state
class State(TypedDict):
    message: str

# Define node
def hello_node(state: State) -> State:
    print("Hello, world!") 
    return {"message": "Hello, world!"}

# Build graph
builder = StateGraph(State)
builder.add_node("hello", hello_node)
builder.set_entry_point("hello")
builder.add_edge("hello", END)

graph = builder.compile()

if __name__ == "__main__":
    result = graph.invoke({"message": ""})
    print(result)
