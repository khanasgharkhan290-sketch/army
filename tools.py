
from crewai.tools import tool
from duckduckgo_search import DDGS


@tool("Search the Web")
def web_search(query: str) -> str:
    """Search the web for general fitness and educational information."""

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No search results found."

        output = []

        for result in results:
            output.append(
                f"Title: {result.get('title', '')}\n"
                f"Summary: {result.get('body', '')}\n"
                f"URL: {result.get('href', '')}"
            )

        return "\n\n".join(output)

    except Exception as e:
        return f"Search unavailable: {str(e)}"
