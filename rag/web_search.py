import os

from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_web(query):

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    context = ""

    for result in response["results"]:

        context += f"""
Title:
{result['title']}

Content:
{result['content']}

Source:
{result['url']}

"""

    return context