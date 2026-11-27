
import asyncio
import os
import streamlit as st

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


# Agent Function
async def call_agent(user_input):

    response = await agent.run(task=user_input)

    output = []

    for message in response.messages:

        if isinstance(message, ToolCallExecutionEvent):

            for tool in message.content:

                output.append(
                    f"Agent is using Tool: {tool.name}"
                )

                output.append(
                    f"Tool Result: {tool.content}"
                )

    output.append(
        f"Agent: {response.messages[-1].content}"
    )

    return "\n\n".join(output)


# --------------------------------
# STREAMLIT PART
# --------------------------------

st.set_page_config(
    page_title="Movie Management Agent",
    page_icon="🎬"
)

st.title("🎬 Movie Management Assistant")
st.caption("Powered by Google Gemini + AutoGen")


# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display Chat History
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User Input
user_input = st.chat_input("Ask about movies...")


if user_input:

    # Display User Message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)


    # Agent Response
    with st.chat_message("assistant"):

        with st.spinner("Agent is working..."):

            try:

                result = asyncio.run(
                    call_agent(user_input)
                )

                st.markdown(result)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result
                })

            except Exception as e:

                st.error(f"Error: {e}")


# Clear Chat Button
if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []
    st.rerun()
