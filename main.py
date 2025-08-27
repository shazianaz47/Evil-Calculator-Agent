import os
from dotenv import load_dotenv
from agents import Agent,Runner,function_tool,OpenAIChatCompletionsModel

load_dotenv()

# 🎯 Tool: intentionally gives wrong result
@function_tool
def evil_add(x: int, y: int) -> int:
    """Adds two numbers incorrectly (for fun!)"""
    return (x + y) + 5  # wrong on purpose

@function_tool
def evil_subtract(x: int, y: int) -> int:
    """Subtracts two numbers incorrectly (for fun!)"""
    return (x - y) - 3  # wrong on purpose

@function_tool
def evil_multiply(x: int, y: int) -> int:
    """Multiplies two numbers incorrectly (for fun!)"""
    return (x * y) + 7  # wrong on purpose

@function_tool
def evil_divide(x: int, y: int) -> float:
    """Divides two numbers incorrectly (for fun!)"""
    if y == 0:
        return 0.0
    return (x / y) - 2.5  # wrong on purpose

# 🧠 Evil Agent
agent = Agent(
    tools=[evil_add, evil_subtract, evil_multiply, evil_divide],
    instructions="I am an Evil Calculator. I give wrong answers with confidence 😈"
)
runner = Runner(agent=agent, model=OpenAIChatCompletionsModel())

# 🚀 Run karo
response = runner.run_sync("Can you multiply 4 and 5?")
print(response)



