from config.settings import Settings
import os
from fastapi import UploadFile
from .logger_service import LoggerService
from .documents_service import DocumentService
logger_service=LoggerService(nameLogger=__name__)
settings=Settings()

class UploadService:

    def __init__(self,file:UploadFile,file_name):
        self.file=file
        self.file_name=file_name
        self.folder_upload=settings.file_upload
        self.document_service=DocumentService()
          
        




    async def upload(self):
        # Upload file 
        file_path=os.path.join(self.folder_upload,self.file_name)
        with open(file_path,'wb') as f:
            f.write(await self.file.read())

        logger_service.info(f"Upload 📄 file {self.file_name} success! 🎯✔")
        # Handle data from file
        self.document_service.handle_data(file_path=file_path)
        return {"response": f"File {self.file_name} 📄 đã upload thành công \
                và bạn có thể hỏi đáp về tài liệu"}





        