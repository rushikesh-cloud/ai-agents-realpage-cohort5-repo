from fastapi import FastAPI
import stock_research_agent
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv('env')

from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.3,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)

app = FastAPI()

class Request(BaseModel):
    query: str

@app.get("/")
async def root():
    return {"message": "Hello World"}
  
@app.post("/get_model_response")
async def get_model_response(request: Request):
    response = stock_research_agent.call_agent(llm, request.query)
    print(response)
    return response
