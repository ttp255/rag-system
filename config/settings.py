from pydantic import BaseModel


class Settings(BaseModel):
    llm_gemini_model:str='gemini-2.5-flash'
    file_upload:str='./file'
    chroma_path:str='./chroma'
    collection_name_chroma:str='chroma_collection'
    embeddings_model:str='BAAI/bge-m3'


