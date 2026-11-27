
import asyncio
import os

from dotenv import load_dotenv
from tools import *
from autogen_agentchat.messages import ToolCallExecutionEvent
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()


# Gemini Model Configuration
model_client = OpenAIChatCompletionClient(
    model="gemini-3.5-flash",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY"),
    model_info={
        "vision": False,
        "function_calling": True,
        "json_output": True,
        "family": "unknown",
        "structured_output": True
    }
)


# Agent Configuration
agent = AssistantAgent(
    name="movie_management_agent",

    model_client=model_client,

    tools=[
        insert_movie,
        insert_hall,
        insert_multiplex,
        show_movies
    ],

    system_message="""
    You are a Movie Management Assistant.

    Use the registered Python tools for database operations.

    When the user asks to show or list movies,
    always call show_movies().

    Do not use workspace inspection or workflow tools
    for database operations.
    """
)


async def call_agent():

    # Chat Loop
    while True:

        user_input = input("User: ")

        if user_input.lower() in ["exit", "quit"]:
            print("ThankYou! Byeee")
            break

        try:

            response = await agent.run(task=user_input)
            for message in response.messages:
                if isinstance(message,ToolCallExecutionEvent):
                    for tool in message.content:
                        print("Agent is using-Tool:",tool.name)

            print("Agent:", response.messages[-1].content)

        except Exception as e:
            print("Error:", e)

    await model_client.close()


# Main Script
if __name__ == "__main__":
    asyncio.run(call_agent())
