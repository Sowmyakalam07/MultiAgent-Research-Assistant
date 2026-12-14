
import os
import re
import requests
import trafilatura

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_tavily import TavilySearch
from bs4 import BeautifulSoup
from readability import Document
from rich import print


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError(
        "TAVILY_API_KEY not found. Please add it to your .env file."
    )


# ==========================================
# INITIALIZE LANGCHAIN TAVILY
# ==========================================

tavily = TavilySearch(
    max_results=5,
    tavily_api_key=TAVILY_API_KEY
)


# ==========================================
# TOOL 1: WEB SEARCH
# ==========================================

@tool
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable information
    on a given topic. Returns titles, URLs and snippets.
    """
    try:
        results = tavily.invoke({
            "query": query
        })

        output = []

        for result in results["results"]:
            output.append(
                f"Title: {result['title']}\n"
                f"URL: {result['url']}\n"
                f"Snippet: {result['content'][:300]}\n"
            )

        if not output:
            return "No search results found."

        return "\n----\n".join(output)

    except Exception as e:
        return f"Web search failed: {str(e)}"

    


# ==========================================
# TOOL 2: SCRAPE URL
# ==========================================

@tool
def scrape_url(url: str) -> str:
    """
    Scrape and extract clean, readable content
    from a URL using multiple extraction strategies.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
    }

    try:

        # ======================================
        # FETCH WEBPAGE
        # ======================================

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        html = response.text

        # ======================================
        # STRATEGY 1: TRAFILATURA
        # Best for articles and blogs
        # ======================================

        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        if extracted and len(extracted.strip()) > 200:

            cleaned = re.sub(r"\s+", " ", extracted)

            return cleaned[:5000]

        # ======================================
        # STRATEGY 2: READABILITY
        # ======================================

        doc = Document(html)

        clean_html = doc.summary()

        soup = BeautifulSoup(
            clean_html,
            "html.parser"
        )

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        if text and len(text.strip()) > 200:

            cleaned = re.sub(r"\s+", " ", text)

            return cleaned[:5000]

        # ======================================
        # STRATEGY 3: BEAUTIFULSOUP FALLBACK
        # ======================================

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        cleaned = re.sub(r"\s+", " ", text)

        if cleaned:
            return cleaned[:5000]

        return "Could not extract meaningful content from the page."

    except requests.exceptions.Timeout:

        return "Request timed out while scraping the URL."

    except requests.exceptions.HTTPError as e:

        return f"HTTP error occurred: {str(e)}"

    except requests.exceptions.RequestException as e:

        return f"Request error occurred: {str(e)}"

    except Exception as e:

        return f"Could not scrape URL: {str(e)}"

