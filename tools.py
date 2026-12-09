from langchain.tools import tool
import requests                                                             #tool for web scrapping
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os                                                                   #for folder and file management
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key = os.getenv("TAVILY_API_KEY"))

#tool_1 = web search tool
@tool
def web_search(query:str)->str:
    '''Search the web for recent and reliable information on a topic. Returns Titles, URLs and snippets.'''
    results = tavily.search(query=query, max_results = 5)

    out =[]

    for r in results["results"]:
        out.append(
            f"Title:{r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\nScore:{r['score']}"
        )
    return "\n-------------------------------------------------------\n".join(out)


#tool_2 = scrape url tool
@tool 
def scrape_url(url: str) -> str:
    '''Scrape and return clean text content from a given URL for deeper reading.'''

    try:         #try and except for error handling
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup= BeautifulSoup(resp.text, "html.parser")

        for tag in soup( ["script", "style", "nav", "footer"]):
            tag.decompose()          #means remove "script", "style", "nav", "footer" bcz we dont need it
        return soup.get_text(separator=" ", strip=True) [:3000]    #retrieving only 3000 words
    
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
  