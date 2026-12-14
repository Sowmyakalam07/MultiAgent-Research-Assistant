# Research Agent

ResearcherAgent is a Streamlit application that uses a multi-agent LangChain pipeline to search the web, scrape a relevant article, write a research report, and provide constructive feedback on the report.

## Features

- Search Agent: searches recent web sources using Tavily.
- Reader Agent: selects a relevant URL and extracts readable content.
- Writer Chain: creates a structured research report.
- Critic Chain: evaluates the report and suggests improvements.
- Streamlit interface: displays pipeline progress and report results.
- Markdown download: allows the final report to be downloaded.

## Project Structure

```text
app.py                  # Streamlit user interface
src/
  agents/agents.py      # Model and LangChain agents
  tools/tools.py        # Web search and scraping tools
  pipelines/pipeline.py # Research pipeline
requirements.txt        # Python dependencies
```

## Requirements

- Python 3.10 or later
- Google Gemini API key
- Tavily API key

## Installation

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Update `src/agents/agents.py` to read the Google key using the correct variable name:

```python
import os

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
```

The `os` module is required here because `os.getenv()` reads the API key from the operating system environment after `python-dotenv` loads `.env`:

```python
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
```

The key name must match both sides. Do not use `OPENAI_API_KEY` unless the variable is actually named `OPENAI_API_KEY` in `.env`.

Alternatively, if no explicit key retrieval is needed, `ChatGoogleGenerativeAI` can read `GOOGLE_API_KEY` directly from the environment:

```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
)
```

In that case, `import os` can be removed from `src/agents/agents.py`.

## Run the Application

```powershell
streamlit run app.py
```

Enter a research topic and select **Run Research Pipeline**.

## Example Topics

- Future of LLMs in the technology industry
- Latest AI agents in 2026
- Roadmap for AGI development in the next five years

## Security

- Never commit `.env` files or API keys to Git.
- Add `.env` to `.gitignore`.
- Rotate an API key immediately if it is accidentally exposed.
