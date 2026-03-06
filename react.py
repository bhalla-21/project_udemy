from dotenv import load_dotenv
import os
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch

load_dotenv()

@tool
def triple(num:float) -> float:
    """Params num : a number to be tripled
    returns the triple of the input number"""

    return (float(num)*3)

tools = [TavilySearch(max_results = 1), triple] 

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash", # Use a currently supported model name
    temperature=0
).bind_tools(tools)

