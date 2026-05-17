from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    llm = ChatGroq(
        model="qwen/qwen3-32b",
        temperature=0.3,
        reasoning_effort="none"
    ) 
    return llm
