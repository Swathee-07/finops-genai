from dotenv import load_dotenv
# crew/llm.py
import os
from crewai import LLM

"""
def get_llm():
    return LLM(
        provider="groq",
        model="groq/llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )
"""

def get_llm():
    return LLM(
        model="groq/meta-llama/llama-4-scout-17b-16e-instruct",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.2,
        max_tokens=512   # IMPORTANT
    )