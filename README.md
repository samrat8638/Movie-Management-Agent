# Movie Management Agent

## About

An educational Python project that demonstrates a movie database
assistant using Microsoft AutoGen, Google Gemini, SQLite, and Streamlit.
The agent accepts natural-language requests and uses registered Python
functions to perform database operations.

## Features

-   Add movie records using `insert_movie`.
-   Create halls associated with movies using `insert_hall`.
-   Associate movies and halls with a multiplex using
    `insert_multiplex`.
-   Retrieve movies for a specified multiplex and hall using
    `show_movies`.
-   Run the agent from a terminal or through a Streamlit chat interface.

The functions are defined in `tools.py`; database connectivity is
handled by `connection.py`.

## Technologies

-   Python and `asyncio`
-   Microsoft AutoGen (`autogen-agentchat`, `autogen-ext[openai]`)
-   Google Gemini API through its OpenAI-compatible endpoint
-   SQLite
-   Streamlit
-   python-dotenv

## Setup

1.  Create and activate a virtual environment:

    ``` powershell
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    ```

2.  Install dependencies:

    ``` powershell
    pip install -r requirements.txt
    ```

3.  Create a `.env` file in the project root:

    ``` env
    GOOGLE_API_KEY=your_gemini_api_key
    ```

4.  Run the terminal version:

    ``` powershell
    python autogenagent.py
    ```

5.  Run the Streamlit version:

    ``` powershell
    streamlit run autoGenStremAgent.py
    ```

Update the script names in these commands if your local filenames are
different. The Gemini model ID configured in the Python code must be
available to your API account.

## Disclaimer

**This project is created strictly for educational, learning, and
demonstration purposes. It is not intended for production use.**
Production deployment would require further security hardening, input
validation, authorization, database constraints, testing, logging,
monitoring, and robust error handling.

Keep your Gemini API key private. Do not commit `.env`, credentials,
confidential information, or database records that you do not have
permission to publish. AI-generated tool arguments and responses may be
inaccurate; verify database operations and results before relying on
them. The project is provided as-is, without warranties or guarantees.

## Publishing to GitHub

Before pushing, ensure `.env` and virtual-environment files are ignored.
Review the SQLite database and include it only if it contains safe
sample data suitable for public sharing.

``` powershell
git init
git add .
git status
git commit -m "Initial commit: Movie Management Agent"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Create an empty GitHub repository first and replace the placeholder URL.
If `origin` is already configured, check it with `git remote -v` rather
than adding it again.
