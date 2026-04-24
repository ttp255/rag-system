from langchain_huggingface import HuggingFaceEndpointEmbeddings
from .logger_service import LoggerService
from config.settings import Settings
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_chroma import Chroma
settings=Settings()
logger_service=LoggerService(nameLogger=__name__)
load_dotenv()


class VectorStoreService:
    def __init__(self):
        
        self.embeddings=HuggingFaceEndpointEmbeddings(
            model=settings.embeddings_model,
           
        )
        
        self._get_vector_store()
        
        
    def _get_vector_store(self): 
        # Get vector store
        self.vector_store=Chroma(
            collection_name=settings.collection_name_chroma,
            persist_directory=settings.chroma_path,
            embedding_function=self.embeddings
        )
        logger_service.info(f'Get vector store success! 🎯')

    
   
    
    def add_vector_store(self,batch:list[Document]):
        # Add batch documents to vectore
        self.vector_store.add_documents(
            documents=batch,
        
        )
        logger_service.info('Add vector store success 🚀!')      
    
    def similarity_search(self,query:str,k=4):
        # Similarity search query by vector store
        results=self.vector_store.similarity_search(query,k=k)
        documents=''.join(
            doc.page_content for doc in results
        )
        logger_service.info(f"Search similarity documents:🎯 {results}")
        return documents
    # def add_vector_store_response(self,response:list[Document]):
    #     self.vector_store.add_documents(documents=response,metada={'source':'agent'})
    #     logger_service.info(f'Add reponse {response} success! 🎯')

