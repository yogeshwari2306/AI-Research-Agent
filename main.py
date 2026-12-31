from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str = Field(description="Research topic")
    summary: str = Field(description="Detailed research summary")
    sources: list[str] = Field(description="Sources used for research")
    tools_used: list[str] = Field(description="Names of tools used")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

tools = [search_tool, wiki_tool, save_tool]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are an AI research assistant that helps generate research papers.

    Your responsibilities:
    1. Understand the user's research question.
    2. Use the available search and Wikipedia tools to gather information.
    3. Generate an accurate and detailed research summary.
    4. Include the sources actually used.
    5. List the tools actually used.
    6. Never invent sources or tool usage.
    7. Use the save tool when the user asks to save the research.
    """,
    response_format=ToolStrategy(ResearchResponse)
)

query = input("What can I help you research? ")

try:
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": query
                }
            ]
        }
    )

    research_response = result["structured_response"]

    print(research_response.model_dump_json(indent=4))

except Exception as e:
    print("Error:", e)