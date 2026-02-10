from duckduckgo_search import DDGS

def search_web(query, max_results=5):
    """
    Search the web using DuckDuckGo.
    """
    try:
        results = DDGS().text(query, max_results=max_results)
        return results
    except Exception as e:
        return [{"error": str(e)}]
