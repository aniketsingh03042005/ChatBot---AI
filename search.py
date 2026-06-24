# search.py
from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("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")
)

def search_web(query):
    response = tavily.search(
        query=query,
        max_results=5
    )

    results = []

    for item in response["results"]:
        results.append(item["content"])

    return "\n".join(results)