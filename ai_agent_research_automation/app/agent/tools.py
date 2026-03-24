from langchain.tools import tool
from app.rag.retriever import get_retriever
import math

retriever = get_retriever()

@tool
def multiply(numbers: str) -> str:
    """Multiply two numbers. Input should be 'a,b'."""
    a, b = map(float, numbers.split(","))
    return str(a * b)

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression."""
    return str(eval(expression))
	
@tool
def search_documents(query: str) -> str:
    """Searches documents and returns relevant information."""
    docs = retriever.get_relevant_documents(query)
    return "\n\n".join(doc.page_content for doc in docs)