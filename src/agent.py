from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import GEMINI_API_KEY
from src.big_query_tool import tool_bigquery
from langgraph.checkpoint.memory import InMemorySaver  


with open("src/system_prompt.txt", "r") as f:
    system_prompt = f.read()

agent = create_agent(
    ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=GEMINI_API_KEY),
    [tool_bigquery],
    checkpointer= InMemorySaver(),
    system_prompt=system_prompt,
)

#TEST

if __name__ == "__main__":

    question1 = "Qual canal teve o maior ROI médio?"
    question2 = "E o menor?"

    for step in agent.stream(
        {"messages": [{"role": "user", "content": question1}]},
        {"configurable": {"thread_id": "1"}},
        stream_mode="values",
    ):
        step["messages"][-1].pretty_print()

    for step in agent.stream(
        {"messages": [{"role": "user", "content": question2}]},
        {"configurable": {"thread_id": "1"}},
        stream_mode="values",
    ):
        step["messages"][-1].pretty_print()