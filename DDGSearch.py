import json
from ddgs import DDGS

get_web_search_results_schema = {
    "name": "get_web_search_results",
    "description": """
    ONLY USE IN THE CASE WHERE THE USER WOULD WANT MORE THAN ONE SOURCE OF INFORMATION REGARDING A TOPIC.
    Makes use of duckduckgos web search API that takes the user input and outputs 3 search result queries associated with it""",
    "parameters": {
        "type": "object",
        "properties": {
            "user_input": {
                "type": "string",
                "description": "user input that functions the same as the user input one would put into a search engine"
            }
        }
    },
    "required": ["user_input"]
}

def get_web_search_results(user_input: str) -> list:

    with DDGS() as ddgs:
        results = ddgs.text(user_input, max_results=3)

    results = list(results)
    # print(json.dumps(results, indent=2))

    return results