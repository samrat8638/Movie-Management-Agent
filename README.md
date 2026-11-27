# 🎬 Movie Management Agent

An educational AI-powered Movie Management Assistant built using **Python, Google Gemini API, Google Antigravity SDK, Microsoft AutoGen, SQLite, and Streamlit**.

This project explores two different AI agent frameworks to interact with a movie database using natural-language instructions and Python tools.

## About

The Movie Management Agent allows users to communicate with a movie database through natural-language prompts.

The project implements two AI agent frameworks:

1. **Google Antigravity SDK** – Uses `Agent` and `LocalAgentConfig` to configure an AI agent and register Python tools.
2. **Microsoft AutoGen** – Uses `AssistantAgent` and `OpenAIChatCompletionClient` to build an AI agent with automatic tool execution.

Both implementations use Google Gemini as the language model and share the same SQLite database and Python database functions.

Streamlit provides an interactive chat interface for both implementations.

## Features

- Natural-language interaction with the Movie Management Assistant.
- Google Gemini API integration.
- Google Antigravity SDK implementation.
- Microsoft AutoGen implementation.
- Python function and tool calling.
- SQLite database integration.
- Movie, hall and multiplex management.
- Terminal-based agent applications.
- Streamlit chat interfaces.
- Asynchronous execution using `asyncio`.

## Database Operations

The following Python functions are registered as agent tools:

| Function | Description |
|---|---|
| `insert_movie()` | Inserts movie details into the database. |
| `insert_hall()` | Creates a hall associated with a movie. |
| `insert_multiplex()` | Associates a movie and hall with a multiplex. |
| `show_movies()` | Retrieves movies for a specified multiplex and hall. |

The functions are defined in `tools.py`, while database connectivity is managed by `connection.py`.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Large Language Model |
| Google Antigravity SDK | AI agent framework |
| Microsoft AutoGen | AI agent framework |
| SQLite | Database |
| Streamlit | Interactive user interface |
| asyncio | Asynchronous execution |
| python-dotenv | Environment variable management |

## Project Structure

```text
Movie-Management-Agent/
│
├── Antigravity_agent.py
├── StreamAntiGravityagent2.py
│
├── autogenagent.py
├── autoGenStremAgent.py
│
├── tools.py
├── connection.py
├── movieDb.sqlite3
│
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samrat8638/Movie-Management-Agent.git
cd Movie-Management-Agent
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Google Gemini API

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Keep your API key private. Never upload `.env` to GitHub.

## Running the Applications

### Google Antigravity SDK

**Terminal application:**

```powershell
python Antigravity_agent.py
```

**Streamlit application:**

```powershell
streamlit run StreamAntiGravityagent2.py
```

### Microsoft AutoGen

**Terminal application:**

```powershell
python autogenagent.py
```

**Streamlit application:**

```powershell
streamlit run autoGenStremAgent.py
```

## Example Prompts

```text
Show movies for multiplex ID 1 and hall ID 1.
```

```text
Insert a movie named Interstellar,
genre Sci-Fi, duration 169 minutes.
```

## Disclaimer

**This project is developed strictly for educational, learning, and demonstration purposes. It is not intended for production use.**

Production deployment would require additional security controls, input validation, authentication, authorization, database constraints, testing, logging, monitoring, and robust error handling.

AI-generated tool arguments and responses may be inaccurate. Verify database operations and results before relying on them.

Keep API credentials private. Do not publish confidential information, private database records, or API keys. API usage may incur charges according to the provider's terms.

The project is provided as-is, without warranties or guarantees.

## Author

**Samrat Dey**

Python | AI Agents | Google Antigravity | Microsoft AutoGen | Gemini API | SQLite | Streamlit

GitHub: [@samrat8638](https://github.com/samrat8638)

Project Repository: [Movie Management Agent](https://github.com/samrat8638/Movie-Management-Agent)

---

Built as a hands-on learning project exploring multiple AI agent frameworks and Python tool integration.