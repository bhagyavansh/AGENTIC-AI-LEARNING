from typing import TypedDict
from langgraph.graph import StateGraph, END


# =========================
# STATE
# =========================

class GraphState(TypedDict):
    query: str
    route: str
    answer: str


# =========================
# NODES
# =========================

def input_node(state):
    print("\nInput Node Running")
    return state


def router_node(state):
    print("Router Node Running")

    query = state["query"].lower()

    # Simple routing logic
    if "weather" in query:
        return {"route": "weather"}

    return {"route": "general"}


def weather_node(state):
    print("Weather Node Running")

    return {
        "answer": "Delhi temperature is 35°C"
    }


def general_node(state):
    print("General Node Running")

    return {
        "answer": "This is a general knowledge question."
    }


def output_node(state):
    print("Output Node Running")
    print("\nFinal Answer:")
    print(state["answer"])

    return state


# =========================
# CONDITIONAL ROUTER
# =========================

def route_decision(state):

    if state["route"] == "weather":
        return "weather"

    return "general"


# =========================
# GRAPH BUILDING
# =========================

builder = StateGraph(GraphState)

builder.add_node("input", input_node)
builder.add_node("router", router_node)
builder.add_node("weather", weather_node)
builder.add_node("general", general_node)
builder.add_node("output", output_node)

builder.set_entry_point("input")

builder.add_edge("input", "router")

builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "weather": "weather",
        "general": "general"
    }
)

builder.add_edge("weather", "output")
builder.add_edge("general", "output")

builder.add_edge("output", END)

graph = builder.compile()


# =========================
# RUN
# =========================

graph.invoke({
    "query": "What is the weather in Delhi?"
})