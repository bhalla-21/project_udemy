from dotenv import load_dotenv

load_dotenv()

from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langgraph.prebuilt import ToolNode

tavily_tool = TavilySearch(max_results=5)


@tool
def AnswerQuestion(answer: str, reflection: dict, search_queries: list[str]):
    """Execute search queries to find information."""
    return tavily_tool.batch([{"query": query} for query in search_queries])


@tool
def ReviseAnswer(answer: str, reflection: dict, search_queries: list[str], references: list[str]):
    """Execute search queries for answer revision."""
    return tavily_tool.batch([{"query": query} for query in search_queries])


execute_tools = ToolNode([AnswerQuestion, ReviseAnswer])
