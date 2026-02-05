import os
import google.generativeai as genai
from core.logger import logger

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-flash-latest")


def router_agent(query: str) -> str:
    prompt = f"""
You are a strict query router.

Choose only one category:

retrieval -> ONLY if query is about internal stored documents like LangChain, FAISS, SynapseRoute docs.
web -> ONLY if query needs latest information (news, current events, live data).
reasoning -> if query is explanation, coding, DSA, math, logic, interview questions.

Return only one word: retrieval / web / reasoning

Query: {query}
"""
    response = model.generate_content(prompt)
    route = response.text.strip().lower()

    if "retrieval" in route:
        route = "retrieval"
    elif "web" in route:
        route = "web"
    else:
        route = "reasoning"

    logger.info(f"Router selected: {route}")
    return route
