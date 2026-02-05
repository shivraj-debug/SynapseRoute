import os
from tavily import TavilyClient

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def tavily_search(query: str):
    response = tavily_client.search(query=query, search_depth="basic", max_results=5)
    return response.get("results", [])
