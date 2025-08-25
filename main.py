from dotenv import load_dotenv
from agents import Agent, Runner, set_tracing_disabled, ModelSettings, OpenAIChatCompletionsModel, function_tool
from openai import AsyncOpenAI
import os
import asyncio

load_dotenv()
set_tracing_disabled(True)

API_KEY = os.getenv("GEMINI_API_KEY")

external_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

# cloning

# @function_tool()
# def get_weather(city: str) -> str:
#     """Returns weather info for the specified city."""
#     return f"The weather in {city} is sunny"

# @function_tool
# def calculator() -> int:
#     """Calculates a mathematical expression and returns the result."""
#     return 4 + 4

# base_agent = Agent(
#     name="Base Agent",
#     instructions="You are a helpful assistant.",
#     model=model,
#     tools=[calculator, get_weather],
# )
# creative_agent = base_agent.clone()

# async def main():
#   result = await Runner.run(
#      creative_agent,
#     "what is weather of karachi?",
#   )


#tool choice 

@function_tool()
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

@function_tool
def calculator() -> int:
     """Calculates a mathematical expression and returns the result."""
     return 4 + 4
    
# Agent can decide when to use tools (default)
agent_auto = Agent(
    name="Smart Assistant",
    instructions="You are a helpful assistant.",
    model=model,
    tools=[calculator, get_weather],
    model_settings=ModelSettings(tool_choice="auto")
)

# Agent MUST use a tool (even if not needed)
# agent_required = Agent(
#     name="Tool User",
#     instructions="You are a helpful assistant.",
#     model=model,  
#     tools=[calculator, get_weather],
#     model_settings=ModelSettings(tool_choice="required")
# )

# # Agent CANNOT use tools (chat only)
# agent_no_tools = Agent(
#     name="Chat Only",
#     instructions="You are a helpful assistant.",
#     model=model,
#     tools=[calculator, get_weather],
#     model_settings=ModelSettings(tool_choice="none")
# )
async def main():
   result = await Runner.run(
    agent_auto,
    "what is the current weather of karachi?",
    max_turns=2  #if max_turns here less than 2 an error will be raised max_turns exceeded
)
   print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())


# name_override , description_override is_enable in tools

@function_tool(name_override="fetch_weather", description_override="Fetches weather information for a given city", is_enabled=True)
def get_weather(city: str) -> str:
    """Returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

@function_tool
def calculator() -> int:
     """Calculates a mathematical expression and returns the result."""
     return 4 + 4

