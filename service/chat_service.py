from config.settings import Settings
from config.prompt import PROMPT
from langchain_google_genai import ChatGoogleGenerativeAI
from .vectorstore_sevice import VectorStoreService
from .logger_service import LoggerService
from langgraph.prebuilt import create_react_agent
from tools import tools_agent
logger_service=LoggerService(nameLogger=__name__)

settings=Settings()



class ChatService:
    def __init__(self):
        self.llm_gemini=settings.llm_gemini_model
        self.prompt=PROMPT
        self._init_agent()
        
    def _init_agent(self):
         # Creat agent for RAG
        self.agent=create_react_agent(
            
            model=ChatGoogleGenerativeAI(
                model=self.llm_gemini,
                temperature=0
            ),
            prompt=self.prompt,
            tools=[tools_agent.query_context,tools_agent.save_vector_store]
        )
    
    def ask_agent(self,query:str):
     
        logger_service.info(f'Ask chat-bot 📞: {query}')
    
       
        return self.agent.invoke({
            'messages':[('user',query)]
        })['messages']


        
        

