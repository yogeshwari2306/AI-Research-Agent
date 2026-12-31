# AI Research Agent

An AI-powered research assistant built using Python, LangChain,
and Groq. The agent researches user-provided topics using web
search and Wikipedia, then generates structured research summaries.

This project demonstrates LLM integration, AI agent development,
tool calling, and structured data handling.

## Features

- AI-powered research using Groq's GPT-OSS 20B model
- Web search integration using DuckDuckGo
- Wikipedia integration for additional information
- Structured research responses using Pydantic
- Tool calling using LangChain
- Save research results to a text file
- Command-line interaction

## Tech Stack

- **Programming Language:** Python
- **AI Framework:** LangChain
- **LLM:** GPT-OSS 20B via Groq
- **Data Validation:** Pydantic
- **Web Search:** DuckDuckGo
- **Knowledge Source:** Wikipedia
- **Environment Management:** python-dotenv

## Project Structure

```text
AI-Research-Agent/
│
├── main.py
├── tools.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Research-Agent.git
cd AI-Research-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can obtain an API key from the Groq developer console.

**Important:** Never upload your actual `.env` file or API keys
to GitHub.

### 5. Run the Agent

```bash
python main.py
```

Enter a research question when prompted.

## Example Research Query

**Input:**

What are AI agents, and how do they differ from traditional
chatbots? Explain their architecture, capabilities, and
real-world applications.

**Expected Output:**

The agent is designed to generate a structured research response
containing:

- Research topic
- Research summary
- Information retrieved through research tools
- Additional structured fields defined in the response model

Research results can also be saved to a text file using the
file-saving tool.

## How It Works

1. The user enters a research topic.
2. The Groq LLM processes the request.
3. LangChain enables the agent to call available tools.
4. DuckDuckGo and Wikipedia retrieve relevant information.
5. Pydantic defines the structured response format.
6. The agent generates a research summary.
7. Research information can be saved to `research_output.txt`.

## Known Issues

### Windows Smart App Control

On some Windows systems, Smart App Control may prevent the
`primp` dependency used by DuckDuckGo Search from loading.

This can produce the following error:

```text
ImportError: DLL load failed while importing primp:
An Application Control policy has blocked this file.
```

This issue has been encountered during local testing.

The error relates to Windows application-control restrictions
on a compiled Python dependency.

The project may work in environments where this dependency
is permitted to load.

## Future Improvements

- Improve source attribution in research summaries
- Add support for exporting research reports
- Improve error handling
- Explore additional research tools
- Develop user friendly frontend 

## Author

Developed by Yogeshwari Bhosale.