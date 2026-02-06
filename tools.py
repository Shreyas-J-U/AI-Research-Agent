from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import Tool

search = DuckDuckGoSearchRun()

def web_search_tool(query: str) -> str:
    return search.run(query)

search_tool = Tool(
    name="web_search",
    func=web_search_tool,
    description="Search the web for factual or recent information."
)

TOOLS = [search_tool]
