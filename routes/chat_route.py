from controller.chat_controller import ChatController
from fastapi import APIRouter
chat_controller=ChatController()
chat_router=APIRouter(prefix='/chat')
@chat_router.post('/')
async def send_messge(message:dict):
    return chat_controller.send_message(message=message)