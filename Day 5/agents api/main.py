import stock_research_agent
from dotenv import load_dotenv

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
while True:
    user_query = input("Enter your query")
    response = stock_research_agent.call_agent(llm, user_query)
    print(response)