import os

from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain.agents import initialize_agent, AgentType




@tool
def multiply(numbers: str) -> str:
    """
    Multiply two numbers.
    Input format: a,b
    Example: 25,4
    """

    a, b = map(int, numbers.split(","))
    return str(a * b)


@tool
def add(numbers: str) -> str:
    """
    Add two numbers.
    Input format: a,b
    Example: 20,30
    """

    a, b = map(int, numbers.split(","))
    return str(a + b)


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


agent = initialize_agent(
    tools=[multiply, add],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)


response = agent.invoke(
    "What is 25 multiplied by 4?"
)

print(response)