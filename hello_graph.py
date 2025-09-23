from langgraph.graph import StateGraph, END
from typing import TypedDict
import math

class State(TypedDict):
    message: str
    number: int

def hello_node(state: State) -> State:
    print("Hello There")
    return {"message": "Hello, world!", "number": 5}

def ask_name_node(state: State) -> State:
    name = "Alice" 
    print(f"What's your name? {name}")
    return {"message": f"Hello, {name}!", "number": state["number"]}

def greet_node(state: State) -> State:
    print(f"Greeting: {state['message']}")
    return {"message": state['message'] + " Nice to meet you!", "number": state["number"]}

def uppercase_node(state: State) -> State:
    result = state["message"].upper()
    print(f"Uppercase: {result}")
    return {"message": result, "number": state["number"]}

def reverse_node(state: State) -> State:
    result = state["message"][::-1]
    print(f"Reversed: {result}")
    return {"message": result, "number": state["number"]}

def farewell_node(state: State) -> State:
    print("Goodbye!")
    return {"message": state['message'] + " Goodbye!", "number": state["number"]}

def summary_node(state: State) -> State:
    print(f"Summary: {state['message']}")
    return {"message": state['message'] + " Have a great day!", "number": state["number"]}


def add_node(state: State) -> State:
    result = state["number"] + 10
    print(f"Adding 10: {state['number']} + 10 = {result}")
    return {"message": state["message"], "number": result}

def multiply_node(state: State) -> State:
    result = state["number"] * 2
    print(f"Multiplying by 2: {state['number']} * 2 = {result}")
    return {"message": state["message"], "number": result}

def factorial_node(state: State) -> State:
    result = math.factorial(state["number"])
    print(f"Factorial: {state['number']}! = {result}")
    return {"message": state["message"], "number": result}



builder = StateGraph(State)

builder.add_node("hello", hello_node)
builder.add_node("ask_name", ask_name_node)
builder.add_node("greet", greet_node)
builder.add_node("uppercase", uppercase_node)
builder.add_node("reverse", reverse_node)
builder.add_node("farewell", farewell_node)
builder.add_node("summary", summary_node)
builder.add_node("add", add_node)
builder.add_node("multiply", multiply_node)
builder.add_node("factorial", factorial_node)

builder.set_entry_point("hello")

builder.add_edge("hello", "ask_name")
builder.add_edge("ask_name", "greet")
builder.add_edge("greet", "uppercase")
builder.add_edge("uppercase", "reverse")
builder.add_edge("reverse", "add")
builder.add_edge("add", "multiply")
builder.add_edge("multiply", "factorial")
builder.add_edge("factorial", "farewell")
builder.add_edge("farewell", "summary")
builder.add_edge("summary", END)

graph = builder.compile()

if __name__ == "__main__":
    result = graph.invoke({"message": "", "number": 3})
    print("Final result:", result)
