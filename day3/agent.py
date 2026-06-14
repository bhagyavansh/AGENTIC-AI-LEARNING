import os
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_experimental.utilities import PythonREPL
from langchain.tools import Tool

from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate

# =========================
# LLM
# =========================

llm = ChatGroq(
    groq_api_key=os.environ.get("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

# =========================
# Search Tool
# =========================

search_tool = DuckDuckGoSearchRun()

search_tool.name = "Search"

search_tool.description = """
Use this tool to search the internet.

For latest news, current events, sports scores,
or recent information use this tool.

After getting search results,
do NOT search again for the same query.

Provide the Final Answer.
"""

# =========================
# Python Tool
# =========================

python_tool = Tool(
    name="Calculator",
    func=PythonREPL().run,
    description="""
Useful for:
- Math
- Calculations
- Python code execution
"""
)

# =========================
# Tools
# =========================

tools = [search_tool, python_tool]

# =========================
# ReAct Prompt
# =========================

template = """
You are a helpful AI assistant.

You have access to these tools:

{tools}

Tool names:

{tool_names}

Rules:

1. Use Search for current information.
2. Use Calculator for calculations.
3. Never repeat the same tool call.
4. After receiving useful information,
   provide Final Answer.
5. Do not enter an infinite loop.

Format:

Question: the user's question
Thought: think about what to do
Action: one of [{tool_names}]
Action Input: input to the action
Observation: result of the action
Thought: I now know the answer
Final Answer: answer for the user

Question: {input}

{agent_scratchpad}
"""

prompt = PromptTemplate.from_template(template)

# =========================
# Agent
# =========================

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# =========================
# Executor
# =========================

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=3,
    early_stopping_method="generate"
)

# =========================
# Chat Loop
# =========================

print("ReAct Agent Started")
print("Type 'exit' to quit")

while True:

    query = input("\nYou: ")

    if query.lower() in ["exit", "quit"]:
        print("Bye!")
        break

    try:

        response = agent_executor.invoke(
            {"input": query}
        )

        print("\nAgent:", response["output"])

    except Exception as e:

        print("\nError:", e)