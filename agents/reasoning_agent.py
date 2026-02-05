import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-flash-latest")


def reasoning_agent(query: str, context=None) -> str:
    prompt = f"""
You are SynapseRoute AI assistant.

Query: {query}
Context: {context}

Give best answer.
"""
    response = model.generate_content(prompt)
    return response.text
