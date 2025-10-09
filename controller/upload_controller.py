from fastapi import UploadFile, File
from fastapi.responses import JSONResponse
from service.upload_service import UploadService
from service.logger_service import LoggerService
logger_service=LoggerService(nameLogger=__name__)
class UploadController:
    def __init__(self,file:UploadFile=File(...)):
        
        self.upload_service=UploadService(file,file.filename)
    async def upload_file(self):
        # TODO: Thêm logic xử lý file ở đây
        # Ví dụ: file.filename, file.file để truy cập tên và nội dung file
        try:

            
            response=await self.upload_service.upload()
            return JSONResponse(content=response)
        except :    

            logger_service.error(f'Error in upload file {self.upload_service.file_name}🔓')
