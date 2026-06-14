import os

from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain.agents import initialize_agent, AgentType


# =====================
# TOOL 1 : Web Search
# =====================

@tool
def web_search(query: str) -> str:
    """
    Search the web for information.
    """

    return f"Searching web for: {query}"


# =====================
# TOOL 2 : Calculator
# =====================

@tool
def calculator(expression: str) -> str:
    """
    Perform math calculations.
    Example:
    25*4
    100/5
    """

    try:
        result = eval(expression)
        return str(result)

    except Exception as e:
        return str(e)


# =====================
# TOOL 3 : Python Runner
# =====================

@tool
def python_runner(code: str) -> str:
    """
    Execute simple Python code.
    """

    try:

        local_vars = {}

        exec(code, {}, local_vars)

        return str(local_vars)

    except Exception as e:
        return str(e)


# =====================
# LLM
# =====================

llm = ChatGroq(
    api_key=os.environ.get("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0
)


# =====================
# AGENT
# =====================

agent = initialize_agent(
    tools=[
        web_search,
        calculator,
        python_runner
    ],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)


# =====================
# TEST
# =====================

response = agent.invoke(
    "Who is elon musk?"
)

print("\nFinal Answer:")
print(response)