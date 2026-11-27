import asyncio
import os
from dotenv import load_dotenv
from tools import *
from google.antigravity import Agent,LocalAgentConfig

load_dotenv()

config = LocalAgentConfig(
    api_key=os.getenv("GOOGLE_API_KEY"),
    model="gemini-3.5-flash-lite",
    tools=[insert_movie,insert_hall,insert_multiplex,show_movies],
    system_instructions="""
    You are a Movie Management Assistant.

    Use the registered Python tools for database operations.
    When the user asks to show or list movies,
    always call show_movies().
    Do not use workspace inspection or workflow tools
    for database operations.
    """
    
)

available_tools:dict={
    "insert_movie":insert_movie,
    "insert_hall":insert_hall,
    "insert_multiplex":insert_multiplex,
    "show_movies":show_movies
}

async def call_agent():
    #chat_loop
    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit","quit"]:
            print("ThankYou! Byeee")
            return
        
        async with Agent(config) as agent:
            
            response = await agent.chat(user_input)
            
            async for tools in response.tool_calls:
                print("Agent Is Using: ",tools.name)
                tool_Args =dict(tools.args) 
                print("tool arguments:",tool_Args)
                # result = available_tools.get(tools.name)(**tool_Args)
                
                func = available_tools.get(tools.name)
                
                if not func:
                    print("Unknow Tool:",tools.name)
                    continue
                result = func(**tool_Args)
                print ("Agent:",result)
#MainScript from where Python will start to execute the Program.

if __name__ =="__main__":
    asyncio.run(main=call_agent())
                
                


