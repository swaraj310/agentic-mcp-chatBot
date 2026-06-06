"""
Groq LLM initialization.
"""

from langchain_groq import ChatGroq

from config.settings import Settings


def get_llm():
    """
    Create and return a Groq LLM instance.
    """

    Settings.validate()

    llm = ChatGroq(
        groq_api_key=Settings.GROQ_API_KEY,
        model_name=Settings.GROQ_MODEL,
        temperature=Settings.TEMPERATURE,
        max_tokens=Settings.MAX_TOKENS,
    )

    return llm