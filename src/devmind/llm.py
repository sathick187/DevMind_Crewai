from crewai import LLM

from devmind.config import GEMINI_API_KEY
import os

def create_llm():
    return LLM(
        model="gemini/gemini-3.1-flash-lite",
        api_key=GEMINI_API_KEY,
    )
 