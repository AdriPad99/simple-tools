import json
from urllib.parse import quote
from Fetch import fetch

get_wiki_search_result_schema = {
    "name": "get_wiki_search_result",
    "description": """
    ONLY USE IF THE USER WANTS A SUBSTANTIVE SUMMARY OF A TOPIC/PERSON/PLACE/CONCEPT, OR WANTS RELIABLE/CONSISTENT RESULTS, OR 
    USE IF THE USERS PROMPT IS WELL-DOCUMENTED(E.G. HISTORICAL EVENTS, PUBLIC FIGURES, SCIENTIFIC CONCEPTS, ETC...)
    Calls the Wikipedia API for the provided user input and returns the page information if it exists""", 
    "parameters": {
        "type": "object",
        "properties": {
            "user_input": {
                "type": "string",
                "description": "The user input which is what the user want the information of"
            }
        }
    },
    "required": ["user_input"]
}

async def get_wiki_search_result(user_input: str) -> dict:

    response = await fetch(f"https://en.wikipedia.org/api/rest_v1/page/summary/{quote(user_input)}")

    if response is None:
        print(f"No Wikipedia article found for '{user_input}'")
        return None

    # print(json.dumps(response, indent=2))

    return response