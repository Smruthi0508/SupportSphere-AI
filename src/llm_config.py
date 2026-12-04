
from crewai import LLM

def get_llm():
    return LLM(
        model="llama3.2:3b",
        custom_openai=True,
        base_url="http://localhost:11434/v1",
        api_key="ollama",
        temperature=0.2
    )
