from langchain_core.tools import tool
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from datetime import datetime

# SAVE RESEARCH TO TEXT FILE
@tool
def save_tool(data: str) -> str:
    """Save research information to a text file."""

    filename = "research_output.txt"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    formatted_text = (
        f"--- Research Output ---\n"
        f"Timestamp: {timestamp}\n\n"
        f"{data}\n\n"
    )

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"

# WEB SEARCH TOOL
search = DuckDuckGoSearchRun()

@tool
def search_tool(query: str) -> str:
    """Search the internet for information about a research topic."""

    return search.run(query)

# WIKIPEDIA TOOL
api_wrapper = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=2000
)

wikipedia = WikipediaQueryRun(
    api_wrapper=api_wrapper
)

@tool
def wiki_tool(query: str) -> str:
    """Search Wikipedia for information about a research topic."""

    return wikipedia.run(query)