from tools.tavily_tool import tavily_search


def web_agent(query: str):
    results = tavily_search(query)

    formatted = []
    for r in results:
        formatted.append({
            "title": r.get("title"),
            "url": r.get("url"),
            "content": r.get("content")
        })

    return formatted
