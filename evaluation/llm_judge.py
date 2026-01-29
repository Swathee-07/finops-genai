# evaluation/llm_judge.py
import os
from langchain_groq import ChatGroq

def get_judge_llm():
    return ChatGroq(
        model="groq/meta-llama/llama-4-scout-17b-16e-instruct",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    )
