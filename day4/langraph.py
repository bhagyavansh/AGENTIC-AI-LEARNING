from typing import TypedDict
from langgraph.graph import StateGraph, END


class GraphState(TypedDict):
    text: str


def input_node(state):
    print("Input Node Running...")
    return {"text": state["text"]}


def process_node(state):
    print("Process Node Running...")
    return {
        "text": state["text"].upper()
    }


def output_node(state):
    print("Output Node Running...")
    print("Final Output:", state["text"])
    return state


builder = StateGraph(GraphState)

builder.add_node("input", input_node)
builder.add_node("process", process_node)
builder.add_node("output", output_node)

builder.set_entry_point("input")

builder.add_edge("input", "process")
builder.add_edge("process", "output")
builder.add_edge("output", END)

graph = builder.compile()

graph.invoke({
    "text": "hello langgraph"
})