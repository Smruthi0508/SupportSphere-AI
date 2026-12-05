
from crewai import LLM


def get_llm():
    return LLM(
        model="ollama/llama3.2:3b",
        base_url="http://localhost:11434",
        api_key="ollama",
        temperature=0.2,
        timeout=180,
        max_tokens=512,
    )
