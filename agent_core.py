import json
import re
from ddgs import DDGS
import wikipedia
import ollama


def fetch_llms(query: str):
    """Fetch LLM recommendations using Ollama (free local API)."""
    try:
        response = ollama.chat(
            model="minimax-m2.5:cloud",
            messages=[
                {
                    "role": "user",
                    "content": f"""You are an AI assistant that recommends LLMs for agentic workflows.

User Query: {query}

INSTRUCTIONS:
- Search your knowledge for latest models
- Return ONLY JSON
- No explanation
- No markdown

FORMAT:
[
  {{
    "name": "",
    "description": "",
    "parameters": "",
    "features": [],
    "tool_support": ""
  }}
]"""
                }
            ]
        )
        return response["message"]["content"]
    except Exception as e:
        print(f"Ollama error: {e}")
        return "[]"


def search_duckduckgo(query: str, max_results: int = 5):
    """Search using DuckDuckGo Instant Answers API."""
    ddg = DDGS()
    results = []
    try:
        for r in ddg.text(query, max_results=max_results):
            results.append({
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "body": r.get("body", "")[:200]
            })
    except Exception as e:
        print(f"DuckDuckGo search error: {e}")
    return results


def search_wikipedia(query: str, max_results: int = 3):
    """Search using Wikipedia API."""
    results = []
    try:
        search_results = wikipedia.search(query, results=max_results)
        for title in search_results:
            try:
                page = wikipedia.page(title)
                results.append({
                    "title": title,
                    "url": page.url,
                    "summary": page.summary[:200]
                })
            except Exception:
                continue
    except Exception as e:
        print(f"Wikipedia search error: {e}")
    return results


def extract_text(response):
    """Extract text from Ollama response."""
    if isinstance(response, str):
        return response
    return ""


def parse_llms(text: str):
    """Parse JSON response from Ollama."""
    if not text:
        return []
    try:
        json_match = re.search(r'\[.*\]', text, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
    except json.JSONDecodeError:
        pass
    return []