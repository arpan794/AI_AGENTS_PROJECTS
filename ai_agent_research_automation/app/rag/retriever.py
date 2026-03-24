from .vector_store import create_vector_store

def get_retriever():
    vectorstore = create_vector_store()
    return vectorstore.as_retriever()