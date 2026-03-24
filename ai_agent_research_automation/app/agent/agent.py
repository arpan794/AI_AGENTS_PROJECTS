from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from .tools import multiply, calculator, search_documents
from .memory import get_memory
import os

def create_agent():
    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini",
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )


    tools = [multiply, calculator, search_documents]

    memory = get_memory()

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        memory=memory,
        verbose=True
    )

    return agent