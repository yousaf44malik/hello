from langgraph.graph import StateGraph, END
from pydantic import BaseModel
import math


# --- State schema with Pydantic ---
class State(BaseModel):
    message: str
    number: int
    updates: list[str] = []  # default empty list


# --- Nodes ---
def hello_node(state: State):
    print("Hello There")
    update = "Update from Hello Node"
    return state.model_copy(update={"updates": state.updates + [update]})


def ask_name_node(state: State):
    name = "Alice"
    print(f"What's your name? {name}")
    update = f"Update from Ask Name Node (name={name})"
    return state.model_copy(update={
        "message": f"Hello, {name}!",
        "updates": state.updates + [update]
    })


def greet_node(state: State):
    print(f"Greeting: {state.message}")
    update = "Update from Greet Node"
    return state.model_copy(update={
        "message": state.message + " Nice to meet you!",
        "updates": state.updates + [update]
    })


def uppercase_node(state: State):
    result = state.message.upper()
    print(f"Uppercase: {result}")
    update = "Update from Uppercase Node"
    return state.model_copy(update={
        "message": result,
        "updates": state.updates + [update]
    })


def reverse_node(state: State):
    result = state.message[::-1]
    print(f"Reversed: {result}")
    update = "Update from Reverse Node"
    return state.model_copy(update={
        "message": result,
        "updates": state.updates + [update]
    })


def farewell_node(state: State):
    print("Goodbye!")
    update = "Update from Farewell Node"
    return state.model_copy(update={
        "message": state.message + " Goodbye!",
        "updates": state.updates + [update]
    })


def summary_node(state: State):
    print(f"Summary: {state.message}")
    update = "Update from Summary Node"
    return state.model_copy(update={
        "message": state.message + " Have a great day!",
        "updates": state.updates + [update]
    })


def add_node(state: State):
    result = state.number + 10
    print(f"Adding 10: {state.number} + 10 = {result}")
    update = f"Update from Add Node ({state.number}+10={result})"
    return state.model_copy(update={
        "number": result,
        "updates": state.updates + [update]
    })


def multiply_node(state: State):
    result = state.number * 2
    print(f"Multiplying by 2: {state.number} * 2 = {result}")
    update = f"Update from Multiply Node ({state.number}*2={result})"
    return state.model_copy(update={
        "number": result,
        "updates": state.updates + [update]
    })


def factorial_node(state: State):
    result = math.factorial(state.number)
    print(f"Factorial: {state.number}! = {result}")
    update = f"Update from Factorial Node ({state.number}!={result})"
    return state.model_copy(update={
        "number": result,
        "updates": state.updates + [update]
    })


# --- Build the graph ---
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

# --- Run ---
if __name__ == "__main__":
    initial_state = State(message="", number=3, updates=[])
    result = graph.invoke(initial_state)
    print("\nFinal result:")
    print(result)
