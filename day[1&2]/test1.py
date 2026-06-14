from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template(
    "Explain {topic} in simple words."
)

print(template.invoke({"topic": "Python"}))