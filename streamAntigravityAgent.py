
import os
import asyncio
import streamlit as st

from dotenv import load_dotenv
from google.antigravity import Agent, LocalAgentConfig,types

from tools import (
    insert_movie,
    insert_hall,
    insert_multiplex,
    show_movies
)

load_dotenv()

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Movie Management AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Management Assistant")
st.caption("AI-powered Movie Database Management System")

# =====================================
# AVAILABLE TOOLS
# =====================================

available_tools = [
    insert_movie,
    insert_hall,
    insert_multiplex,
    show_movies
]

# =====================================
# SYSTEM INSTRUCTION
# =====================================

SYSTEM_INSTRUCTION = """
You are a Movie Database Management Assistant.

You can perform these operations:

1. Insert movie details.
2. Create a hall for a movie.
3. Create a multiplex association.
4. Show movies using multiplex_id and hall_id.

IMPORTANT RULES:

- For showing movies, ALWAYS use show_movies.
- show_movies requires both multiplex_id and hall_id.
- Never invent IDs.
- Ask the user for missing IDs.
- Use the correct argument names.
- Do not claim an operation succeeded unless the tool confirms it.
- Explain database errors clearly.
- Present movie details in a readable format.
"""

# =====================================
# AGENT EXECUTION
# =====================================

async def run_agent(user_input):

    config = LocalAgentConfig(
        api_key=os.getenv("GOOGLE_API_KEY"),
        tools=available_tools,
        capabilities= types.CapabilitiesConfig(
            enable_subagents=False
        )
    )

    async with Agent(config) as agent:

        response = await agent.chat(
            user_input
        )

        return await response.text()


# =====================================
# SESSION STATE
# =====================================

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []


# =====================================
# DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =====================================
# CHAT INPUT
# =====================================

user_input = st.chat_input(
    "Ask about movies, halls or multiplexes..."
)

if user_input:

    # Display user message
    with st.chat_message("user"):

        st.markdown(user_input)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Generate agent response
    with st.chat_message("assistant"):

        with st.spinner("Agent is processing..."):

            try:

                answer = asyncio.run(
                    run_agent(user_input)
                )

                st.markdown(answer)

            except Exception as e:

                answer = f"Error: {str(e)}"

                st.error(answer)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.header("⚙️ Settings")

    st.success("Movie Database Assistant")

    st.divider()

    st.subheader("Available Operations")

    st.write("🎬 Insert Movie")
    st.write("🏢 Create Hall")
    st.write("🏬 Create Multiplex")
    st.write("🔍 Show Movies")

    st.divider()

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.chat_history = []

        st.rerun()
