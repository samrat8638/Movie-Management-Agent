
import asyncio
import os
from dotenv import load_dotenv
from tools import *
from google.antigravity import Agent, LocalAgentConfig

load_dotenv()

config = LocalAgentConfig(
    api_key=os.getenv("GOOGLE_API_KEY"),
    model="gemini-3.5-flash-lite",
    tools=[
        insert_movie,
        insert_hall,
        insert_multiplex,
        show_movies
    ]
)

available_tools = {
    "insert_movie": insert_movie,
    "insert_hall": insert_hall,
    "insert_multiplex": insert_multiplex,
    "show_movies": show_movies
}


async def call_agent():

    async with Agent(config) as agent:

        while True:

            user_input = input("User: ")

            if user_input.lower() in ["exit", "quit"]:
                print("ThankYou! Byeee")
                break

            response = await agent.chat(user_input)

            async for tool_call in response.tool_calls:

                print("Tool Name:", tool_call.name)
                print("Tool Arguments:", tool_call.args)

                function = available_tools.get(tool_call.name)

                if function is None:
                    print("Unknown tool:", tool_call.name)
                    continue

                result = function(**dict(tool_call.args))

                print("Agent:", result)


if __name__ == "__main__":
    asyncio.run(call_agent())
