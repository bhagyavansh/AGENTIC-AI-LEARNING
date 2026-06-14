from typing import TypedDict

from langgraph.graph import StateGraph, END
from langgraph.types import interrupt


# ======================
# STATE
# ======================

class GraphState(TypedDict):
    query: str
    approval: str
    answer: str


# ======================
# NODES
# ======================

def input_node(state):
    print("\nInput Node")
    return state


def draft_node(state):
    print("\nDraft Node")

    return {
        "answer": f"Draft response for: {state['query']}"
    }


def approval_node(state):
    print("\nWaiting For Human Approval...")

    approval = interrupt(
        {
            "message": "Approve this response?",
            "draft": state["answer"]
        }
    )

    return {
        "approval": approval
    }


def final_node(state):
    print("\nFinal Node")

    if state["approval"].lower() == "yes":
        print("Approved")
        print(state["answer"])
    else:
        print("Rejected")

    return state


# ======================
# GRAPH
# ======================

builder = StateGraph(GraphState)

builder.add_node("input", input_node)
builder.add_node("draft", draft_node)
builder.add_node("approval", approval_node)
builder.add_node("final", final_node)

builder.set_entry_point("input")

builder.add_edge("input", "draft")
builder.add_edge("draft", "approval")
builder.add_edge("approval", "final")
builder.add_edge("final", END)

graph = builder.compile()