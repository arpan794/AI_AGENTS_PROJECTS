from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from .embeddings import get_embeddings

def create_vector_store():
    loader = TextLoader("data/sample_docs.txt")
    docs = loader.load()

    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore