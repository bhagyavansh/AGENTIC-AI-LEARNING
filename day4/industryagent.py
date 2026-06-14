from typing import TypedDict

from langgraph.graph import StateGraph, END


# ==================================
# STATE
# ==================================

class SupportState(TypedDict):
    query: str
    department: str
    resolved: bool
    response: str


# ==================================
# ROUTER NODE
# ==================================

def router_node(state):

    query = state["query"].lower()

    print("\nRouter Running")

    if "payment" in query or "refund" in query:
        return {"department": "billing"}

    elif "login" in query or "error" in query:
        return {"department": "tech"}

    else:
        return {"department": "general"}


# ==================================
# BILLING NODE
# ==================================

def billing_node(state):

    print("Billing Team Handling")

    return {
        "resolved": True,
        "response": "Billing issue resolved successfully."
    }


# ==================================
# TECH NODE
# ==================================

def tech_node(state):

    print("Tech Team Handling")

    # Simulate unresolved issue

    return {
        "resolved": False,
        "response": "Technical issue needs investigation."
    }


# ==================================
# GENERAL NODE
# ==================================

def general_node(state):

    print("General Support Handling")

    return {
        "resolved": True,
        "response": "General query answered."
    }


# ==================================
# ESCALATION NODE
# ==================================

def human_agent_node(state):

    print("Escalated To Human Agent")

    return {
        "response": "Human support agent will contact you shortly."
    }


# ==================================
# OUTPUT NODE
# ==================================

def output_node(state):

    print("\nFINAL RESPONSE:")
    print(state["response"])

    return state


# ==================================
# ROUTING FUNCTIONS
# ==================================

def department_router(state):

    return state["department"]


def escalation_router(state):

    if state["resolved"]:
        return "resolved"

    return "escalate"


# ==================================
# BUILD GRAPH
# ==================================

builder = StateGraph(SupportState)

builder.add_node("router", router_node)

builder.add_node("billing", billing_node)
builder.add_node("tech", tech_node)
builder.add_node("general", general_node)

builder.add_node("human_agent", human_agent_node)
builder.add_node("output", output_node)

builder.set_entry_point("router")

# Department Routing

builder.add_conditional_edges(
    "router",
    department_router,
    {
        "billing": "billing",
        "tech": "tech",
        "general": "general"
    }
)

# Billing

builder.add_conditional_edges(
    "billing",
    escalation_router,
    {
        "resolved": "output",
        "escalate": "human_agent"
    }
)

# Tech

builder.add_conditional_edges(
    "tech",
    escalation_router,
    {
        "resolved": "output",
        "escalate": "human_agent"
    }
)

# General

builder.add_conditional_edges(
    "general",
    escalation_router,
    {
        "resolved": "output",
        "escalate": "human_agent"
    }
)

builder.add_edge("human_agent", "output")

builder.add_edge("output", END)

graph = builder.compile()


# ==================================
# RUN
# ==================================

graph.invoke({
    "query": "My payment failed",
    "department": "",
    "resolved": False,
    "response": ""
})