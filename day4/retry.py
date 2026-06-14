from typing import TypedDict

from langgraph.graph import StateGraph, END


# ==========================
# STATE
# ==========================

class GraphState(TypedDict):
    retry_count: int
    status: str
    result: str


# ==========================
# TOOL NODE
# ==========================

def tool_node(state):

    print("\nTool Node Running")

    retry_count = state["retry_count"]

    # Simulate failure for first 2 attempts
    if retry_count < 2:

        print("Tool Failed")

        return {
            "status": "error"
        }

    print("Tool Success")

    return {
        "status": "success",
        "result": "Data Retrieved Successfully"
    }


# ==========================
# RETRY NODE
# ==========================

def retry_node(state):

    retries = state["retry_count"] + 1

    print(f"Retry Attempt: {retries}")

    return {
        "retry_count": retries
    }


# ==========================
# OUTPUT NODE
# ==========================

def output_node(state):

    print("\nOutput Node")

    print(state["result"])

    return state


# ==========================
# ROUTER
# ==========================

def decide_next_step(state):

    if state["status"] == "success":
        return "output"

    if state["retry_count"] >= 3:
        return "end"

    return "retry"


# ==========================
# GRAPH
# ==========================

builder = StateGraph(GraphState)

builder.add_node("tool", tool_node)
builder.add_node("retry", retry_node)
builder.add_node("output", output_node)

builder.set_entry_point("tool")

builder.add_conditional_edges(
    "tool",
    decide_next_step,
    {
        "output": "output",
        "retry": "retry",
        "end": END
    }
)

builder.add_edge("retry", "tool")

builder.add_edge("output", END)

graph = builder.compile()


# ==========================
# RUN
# ==========================

graph.invoke(
    {
        "retry_count": 0,
        "status": "",
        "result": ""
    }
)