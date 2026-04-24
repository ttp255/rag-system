from langchain.tools import tool
from service.vectorstore_sevice import VectorStoreService
from langchain_core.documents import Document
from service.logger_service import LoggerService
vector_service=VectorStoreService()
logger_service=LoggerService(nameLogger=__name__)
@tool
 # Tool query context from agent
def query_context(query:str):
    """Retrieve context from document"""
    return vector_service.similarity_search(query)


@tool
def save_vector_store(response:str):
    """Save response to vector store"""
    vector_service.add_vector_store([Document(page_content=response)])
    logger_service.info(f'Add response {response} success! 🎯')
