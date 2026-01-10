from langgraph.prebuilt import create_react_agent
from tools import tools_list

def call_agent(llm, user_query: str):
    agent = create_react_agent(
        model=llm,
        tools=tools_list,
        prompt="""You are a stock market analyst who can do fundamental and technical analysis using the given tools"""
    )

    # Run the agent
    resposne = agent.invoke(
        {"messages": [{"role": "user", "content": user_query}]}
    )
    return resposne['messages'][-1].content