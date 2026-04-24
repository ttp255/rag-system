from fastapi.responses import JSONResponse
from service.chat_service import ChatService

class ChatController:
    def __init__(self):
        self.chat_service=ChatService()
    def send_message(self,message: dict):
        # TODO: Thêm logic xử lý tin nhắn ở đây
        # Ví dụ: message là {"text": "Nội dung tin nhắn"}
        
        respone=self.chat_service.ask_agent(message['text'])[-1].content
        return JSONResponse(content={'response':respone})