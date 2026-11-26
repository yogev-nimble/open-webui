from __future__ import annotations

from open_webui.retrieval.web.main import SearchResult, get_filtered_results
from web_router import WebRouter


def search_webrouter(
    query: str,
    count: int,
    filter_list: list[str] | None = None,
) -> list[SearchResult]:
    """Search using WebRouter and return the results as a list of SearchResult objects.

    WebRouter needs no API key: without one it searches through its keyless backends.
    Provider keys it finds in the environment, such as TAVILY_API_KEY or EXA_API_KEY,
    add those backends and fall back between them when one fails.

    Args:
        query (str): The query to search for
        count (int): The maximum number of results to return
        filter_list (list[str] | None): The domains to allow or block

    Returns:
        A list of SearchResult objects.
    """
    with WebRouter() as router:
        response = router.search(query, max_results=count, data_apis=False)

    results = [{'url': result.url, 'title': result.title, 'snippet': result.description} for result in response.results]
    if filter_list:
        results = get_filtered_results(results, filter_list)

    return [
        SearchResult(
            link=result['url'],
            title=result['title'],
            snippet=result['snippet'],
        )
        for result in results[:count]
    ]
