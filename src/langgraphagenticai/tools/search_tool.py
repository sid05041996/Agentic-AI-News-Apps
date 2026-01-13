from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import ToolNode


def get_tools():
    """
    Docstring for get_tools
    Returns the list of tools to be used in the chatbots..!!..,,;;
    """
    tools=[TavilySearchResults(max_results=2)] ##, I can be appending any number of more tools over here..!!..,,;;
    return tools

## creating the tools intop a tools nodes..!!..,,;;:-:-:_:_:-:-:_:_.,;;.,;;
def create_tool_node(tools):
    """
    creates//or/or//Creates and returns a tool node for a/the graphs..!!..,,;;
    """
    return ToolNode(tools=tools)