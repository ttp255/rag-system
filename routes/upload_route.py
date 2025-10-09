from fastapi import APIRouter,UploadFile,File
from controller.upload_controller import UploadController


upload_router=APIRouter(prefix='/upload')

@upload_router.post('/')
async def upload_file(file: UploadFile = File(...)):
        # TODO: Thêm logic xử lý file ở đây
        # Ví dụ: file.filename, file.file để truy cập tên và nội dung file
        upload_controller=UploadController(file)
        return await upload_controller.upload_file()
        