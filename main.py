from agent_core import fetch_llms, extract_text, parse_llms, search_duckduckgo, search_wikipedia


def run(query):
    # Ollama local LLM
    text = fetch_llms(query)
    ollama_data = parse_llms(text)

    # DuckDuckGo search
    ddg_results = search_duckduckgo(query)

    # Wikipedia search
    wiki_results = search_wikipedia(query)

    return {
        "ollama": ollama_data,
        "duckduckgo": ddg_results,
        "wikipedia": wiki_results
    }


if __name__ == "__main__":
    q = input("Enter query: ")

    result = run(q)

    print("\n=== Ollama Results ===")
    for r in result.get("ollama", []):
        print(r)

    print("\n=== DuckDuckGo Results ===")
    for r in result.get("duckduckgo", []):
        print(r)

    print("\n=== Wikipedia Results ===")
    for r in result.get("wikipedia", []):
        print(r)