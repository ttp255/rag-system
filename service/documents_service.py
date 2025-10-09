from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyMuPDFLoader,
    UnstructuredWordDocumentLoader
)                     
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .logger_service import LoggerService
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from config.settings import Settings
import os
from dotenv import load_dotenv
from .vectorstore_sevice import VectorStoreService
logger_service=LoggerService(nameLogger=__name__)

settings=Settings()
load_dotenv()
class DocumentService:
    def __init__(self) -> None:
        self.embeddings=HuggingFaceEndpointEmbeddings(
            model=settings.embeddings_model
        )
        self.vector_store=VectorStoreService()
    



    
    def _prepare_data(self,file_path:str):
        # Load data from file
        try:
            # Load file pdf
            if file_path.endswith('.pdf'):
                loader=PyMuPDFLoader(file_path=file_path)            
                docs=loader.load()
            # Load file txt,md
            elif file_path.endswith(('.txt','.md')):
                with open(file_path,'r') as f:
                    docs=[Document(
                        page_content=f.read(),
                        metadata={'source':os.path.basename(file_path)}
                    )]
            # Load file docx
            elif file_path.endswith('.docx'):
                loader=UnstructuredWordDocumentLoader(file_path)
                docs=loader.load()
        
            logger_service.info(f'Prepare data from {os.path.basename(file_path)} success!🎯')
            return docs
        except:
            logger_service.error(
                f'Error preparing data from file {os.path.basename(file_path)} 😢'
            )
    
    
    def _split_documents(self,docs:list[Document],chunk_size=1000,chunk_overlap=200):
        #Chunking document 
        text_splitter=RecursiveCharacterTextSplitter(
            separators=['\n\n','\n',' ','.'],
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            add_start_index=True
        )
        chunks=text_splitter.split_documents(docs)
        logger_service.info(f'Split documents into {len(chunks)} chunks!🎯')
        return chunks
    
    

    # Load documents and save vector store
    def _save_vector_store(self,chunks:list[Document]):
        # Get batch data
        batch_data=self._get_batch_data(chunks)
        for batch in batch_data:
            #Save documents by each batch, batch size=16
            self.vector_store.add_vector_store(batch)
        logger_service.info('Load db succes! 🎯✔')
    
    
    # Get batch data
    def _get_batch_data(self,chunks:list[Document],batch_size=16):
        num_batch=len(chunks)//batch_size
        batch_data=[
         
            chunks[i*batch_size:(i+1)*batch_size]
            for i in range(num_batch)
        ]
        if len(chunks)%batch_size!=0:
            batch_data.append(
             chunks[num_batch*batch_size:]
            )
        logger_service.info(f'Document split to {len(batch_data)} batch 🎯')
        return batch_data
   
   
    # Handle data from file path
    def handle_data(self,file_path:str):
        #Load data
        docs=self._prepare_data(file_path)
        # Chunking documents
        chunks=self._split_documents(docs)
        # Save documents by vector store
        self._save_vector_store(chunks)





