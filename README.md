# 🤖 Recurse

**Recurse** is a terminal-based AI coding agent powered by **Google Gemini 2.5 Flash**. Give it a working directory, describe what you need, and the agent autonomously reads files, writes code, lists directories, and runs Python scripts — all through Gemini's function-calling capabilities.

## ✨ Features

- **Interactive CLI** — Conversational interface where you describe tasks in natural language
- **File Reading** — Read the contents of any file inside the working directory (up to 5 000 characters)
- **File Writing** — Create or overwrite files, with automatic parent directory creation
- **Directory Listing** — List files and subdirectories with sizes and type info
- **Python Execution** — Run Python files as subprocesses with optional CLI arguments
- **Agentic Loop** — The agent iterates autonomously (up to 20 steps per prompt) until the task is complete
- **Verbose Mode** — Optional token-usage logging to monitor prompt / response costs
- **Sandboxed Paths** — All tool operations resolve paths relative to the working directory

## 🧠 How It Works

Recurse implements an **agentic loop** pattern:

```
User Prompt
    │
    ▼
┌──────────────────────┐
│  Gemini 2.5 Flash    │
│  (with tool schemas) │
└──────────┬───────────┘
           │
     ┌─────┴─────┐
     │ Function   │  ◄── get_file_info, get_file_content,
     │ Call?      │      write_file, run_python_file
     └─────┬─────┘
       Yes │         No
           ▼          ▼
   Execute tool    Print model
   & feed result   response
   back to Gemini  ── DONE
           │
           └──► Loop (up to 20 iterations)
```

1. **User prompt** is sent to Gemini along with tool schemas defined in `functions/schemas_for_llm/`.
2. If Gemini responds with a **function call**, the agent executes the corresponding Python function via `callFunctions.py` and feeds the result back.
3. This loop continues until Gemini produces a **text response** (task complete) or the maximum iteration count is reached.

## 🔧 Available Tools

The agent exposes four tools to the LLM:

| Tool | Description | Parameters |
|------|-------------|------------|
| `get_file_info` | Lists files in a directory with file sizes and directory flags | `directory` (relative path, defaults to `.`) |
| `get_file_content` | Reads a file's contents (capped at 5 000 chars) | `file_path` (relative path) |
| `write_file` | Writes text content to a file, creating parent directories as needed | `file_path`, `content` |
| `run_python_file` | Executes a `.py` file as a subprocess and captures stdout/stderr | `python_file_path`, `args` (optional list) |

Each tool has a corresponding schema in `functions/schemas_for_llm/` and an implementation in `functions/`.

## 📁 Project Structure

```
codingAgent/
├── main.py                     # Entry point — sets up working dir & interactive loop
├── query.py                    # Sends prompts to Gemini & processes responses
├── callFunctions.py            # Routes function calls to the correct tool
├── prompts.py                  # System prompt for the AI agent
├── logger.py                   # Token usage logging utility
├── test_get_file_info.py       # Manual test script for tool functions
├── pyproject.toml              # Project metadata & dependencies
├── .env                        # Gemini API key (not committed)
│
├── functions/                  # Tool implementations
│   ├── get_file_info.py        # List directory contents
│   ├── get_file_content.py     # Read file contents
│   ├── write_file.py           # Write to files
│   ├── run_python_file.py      # Execute Python scripts
│   └── schemas_for_llm/        # Gemini function-calling schemas
│       ├── list_available_functions.py
│       ├── schema_get_file_info.py
│       ├── schema_get_file_content.py
│       ├── schema_write_file.py
│       └── schema_run_python_file.py
│
└── calculator/                 # Sample project for agent testing
    ├── main.py                 # CLI calculator entry point
    ├── tests.py                # Unit tests (unittest)
    └── pkg/
        ├── calculator.py       # Calculator evaluation logic
        └── render.py           # JSON output formatting
```

## 🛠 Tech Stack

- **Language:** Python 3.14
- **LLM:** Google Gemini 2.5 Flash (via `google-genai` SDK v1.12.1)
- **Package Manager:** [uv](https://docs.astral.sh/uv/)
- **Environment:** `python-dotenv` for API key management

## 📋 Prerequisites

- **Python** ≥ 3.14
- **uv** — Install from [docs.astral.sh/uv](https://docs.astral.sh/uv/)
- **Gemini API Key** — Get one from [Google AI Studio](https://aistudio.google.com/apikey)

## 🚀 Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/DevAggarwal03/codingAgent.git
   cd codingAgent
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Configure your API key**

   Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## 💻 Usage

**Start the agent:**

```bash
uv run main.py
```

**Interactive setup:**

```
Specify the working Directory where you would like the agent to work on: ./calculator
Use the verbose option? (YES/NO): YES

starting agent...

AGENT: What would you like to do?
> Run the tests and tell me if they all pass
```

- **Working Directory** — The agent can only access files inside this directory.
- **Verbose Mode** — Type anything other than `NO` (or leave empty) to enable token usage logging.
- **Multiple prompts** — After the agent completes a task, it loops back and asks for the next instruction.
- **Exit** — Press `Ctrl+C` at any time to quit.

## 🧮 Calculator Example

The `calculator/` directory is a sample project included for testing the agent. It implements a simple CLI calculator that evaluates arithmetic expressions.

**Run it directly:**

```bash
cd calculator
python main.py "3 + 5 * 2"
```

**Or ask the agent to interact with it** by setting `./calculator` as the working directory and giving instructions like:

- *"Run the tests and tell me if they pass"*
- *"Add a power operator to the calculator"*
- *"Read main.py and explain what it does"*

## 🧪 Running Tests

The calculator sub-project includes a unit test suite:

```bash
cd calculator
python -m unittest tests.py -v
```

To run the manual tool function tests from the project root:

```bash
uv run test_get_file_info.py
```

> **Note:** The manual test file has most test calls commented out — uncomment the ones you want to run.
