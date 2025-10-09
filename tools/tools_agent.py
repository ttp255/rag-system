from langchain.tools import tool
from service.vectorstore_sevice import VectorStoreService
vector_service=VectorStoreService()

@tool
 # Tool query context from agent
def query_context(query:str):
    """Retrieve context from document"""
    return vector_service.similarity_search(query)