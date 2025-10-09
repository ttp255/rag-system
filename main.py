from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware 
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from routes.chat_route import chat_router
from routes.upload_route import upload_router
import os
from config.settings import Settings

# Disable cache 
class NoCacheMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        if request.url.path.startswith("/static/"):
            response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
            response.headers["Pragma"] = "no-cache"
            response.headers["Expires"] = "0"
        return response

app = FastAPI()
app.add_middleware(NoCacheMiddleware)

os.makedirs(Settings().chroma_path,exist_ok=True)# set up folder for chroma_db
os.makedirs(Settings().file_upload,exist_ok=True)# set up folder for file upload

origins = [

    "http://localhost",
    "http://127.0.0.1:8000/",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Mount static files (CSS, JS, images)

app.mount("/static", StaticFiles(directory="static"), name="static")

# Point to templates folder
templates = Jinja2Templates(directory="templates")
app.include_router(chat_router,tags=['chat'])
app.include_router(upload_router,tags=['upload'])

# Home page
@app.get('/',response_class=HTMLResponse)
def homepage(req:Request):
    return templates.TemplateResponse('index.html',{"request": req})



if __name__=='__main__':
    import uvicorn
    port=8000
    uvicorn.run('main:app',port=port,reload=True)
    