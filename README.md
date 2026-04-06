# AgentLens

An AI-powered LLM recommendation agent that searches across multiple sources to find the best language models for your needs.

## Features

- **Ollama Integration** - Get LLM recommendations from local AI models
- **DuckDuckGo Search** - Real-time web search results
- **Wikipedia Search** - Factual information from Wikipedia

## Installation

```bash
uv pip install -e .
```

## Usage

```bash
python main.py
```

Enter a query to search for LLM recommendations across all integrated APIs.

## Dependencies

- ollama
- openai
- pandas
- python-dotenv
- streamlit
- ddgs
- wikipedia
- httpx