
import asyncio
import os
import streamlit as st

from dotenv import load_dotenv
from tools import *
from google.antigravity import Agent, LocalAgentConfig, types

load_dotenv()

st.set_page_config(
    page_title="Movie Management Agent",
    page_icon="🎬"
)

st.title("🎬 Movie Management Assistant")

# Agent configuration
config = LocalAgentConfig(
    api_key=os.getenv("GOOGLE_API_KEY"),
    model="gemini-3.5-flash-lite",
    tools=[
        insert_movie,
        insert_hall,
        insert_multiplex,
        show_movies
    ],
    system_instructions="""
    You are a Movie Management Assistant.

    Use the registered Python tools for database operations.
    When the user asks to show or list movies,
    always call show_movies().
    Do not use workspace inspection or workflow tools
    for database operations.
    """,
    capabilities=types.CapabilitiesConfig(
        enable_subagents=False
    )
)

# Available tools dictionary
available_tools: dict = {
    "insert_movie": insert_movie,
    "insert_hall": insert_hall,
    "insert_multiplex": insert_multiplex,
    "show_movies": show_movies
}


# Agent function
async def call_agent(user_input):

    async with Agent(config) as agent:

        response = await agent.chat(user_input)

        results = []

        async for tool in response.tool_calls:

            print("Agent Is Using:", tool.name)

            tool_Args = dict(tool.args)

            print("Tool arguments:", tool_Args)

            func = available_tools.get(tool.name)

            if not func:
                results.append(f"Unknown Tool: {tool.name}")
                continue

            result = func(**tool_Args)

            print("Agent:", result)

            results.append(str(result))

        return "\n".join(results) if results else "No tool was executed."


# Streamlit chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
user_input = st.chat_input("Ask about movies...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Agent is working..."):

            # Main script execution
            if __name__ == "__main__":
                result = asyncio.run(call_agent(user_input))

            st.markdown(result)

    st.session_state.messages.append({
        "role": "assistant",
        "content": result
    })
