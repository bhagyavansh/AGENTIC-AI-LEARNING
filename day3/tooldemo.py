from langchain.tools import tool

# Custom Tool
@tool
def multiply(a: int, b: int) -> int:
    """
    Multiply two numbers and return the result.
    """
    return a * b


@tool
def add(a: int, b: int) -> int:
    """
    Add two numbers and return the result.
    """
    return a + b


# Tool ko direct call karna
result1 = multiply.invoke({
    "a": 5,
    "b": 10
})

result2 = add.invoke({
    "a": 20,
    "b": 30
})

print("Multiply Result:", result1)
print("Add Result:", result2)