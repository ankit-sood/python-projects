from langchain_community.llms import Ollama
from app.config import Config

def get_llm():

    llm = Ollama(
        model=Config.OLLAMA_MODEL,
        base_url=Config.OLLAMA_URL,
        temperature=0.3
    )
    return llm