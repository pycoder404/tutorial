# https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/quickstart.html
# file path: tutorial/autogen/quick_start.py
import asyncio
import os
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import ModelFamily


# deepseek的api和openai保持一致，如果有openai的key,可以使用openai的key 
model_client = OpenAIChatCompletionClient(
    model="deepseek-chat",   # chat,reasoner
    api_key=os.getenv("DEEPSEEK_API_KEY"),   # 国内推荐使用deepseek，便宜不用挂代理
    base_url="https://api.deepseek.com/v1/",
    model_info={
        "vision": False,
        "function_calling": True,
        "json_output": False,
        "family": ModelFamily.R1,
        "structured_output": True,
    }
)

async def get_weather(city: str) -> str:
    """Get the weather for a given city."""
    return f"The weather in {city} is 73 degrees and Sunny."


agent = AssistantAgent(
    name="weather_agent",
    model_client=model_client,
    tools=[get_weather],
    system_message="You are a helpful assistant.",
    reflect_on_tool_use=True,
    model_client_stream=True,  # Enable streaming tokens from the model client.
)


async def main() -> None:
    await Console(agent.run_stream(task="What is the weather in New York?"))
    # Close the connection to the model client.
    await model_client.close()

if __name__ == "__main__":
    asyncio.run(main())

# 输出如下
# ---------- TextMessage (user) ----------
# What is the weather in New York?
# ---------- ModelClientStreamingChunkEvent (weather_agent) ----------
# I'll check the weather in New York for you.
# ---------- ToolCallRequestEvent (weather_agent) ----------
# [FunctionCall(id='call_00_Hwq2is2SVgEB044rMhRySz4N', arguments='{"city": "New York"}', name='get_weather')]
# ---------- ToolCallExecutionEvent (weather_agent) ----------
# [FunctionExecutionResult(content='The weather in New York is 73 degrees and Sunny.', name='get_weather', call_id='call_00_Hwq2is2SVgEB044rMhRySz4N', is_error=False)]
# ---------- ModelClientStreamingChunkEvent (weather_agent) ----------
# The weather in New York is currently 73 degrees Fahrenheit and sunny