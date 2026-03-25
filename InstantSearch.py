import json
from urllib.parse import quote
from Fetch import fetch

get_duckduckgo_instant_search_result_schema = {
    "name" : "get_duckduckgo_search_result",
    "description" : """ONLY USE IF THE USER WANTS DIRECT ONE-LINE ANSWERS, OR CALCULATIONS/CONVERSIONS, OR QUICK ENTITY LOOKUPS WHEN 
    THEY JUST NEED A FAST STRUCTURED FACT. 
    Calls the duckduckgo instant search API and returns a result if one exists""",
    "parameters" : {
        "type" : "object",
        "properties" : {
            "user_search": {
                "type" : "string",
                "description": "The user information that they want searched (e.g. information that would be put into a search bar in a search engine)"
            }
        }
    },
    "required": ["user_search"]
}

async def get_duckduckgo_instant_search_result(user_search: str) -> dict:
    
    response = await fetch(f"https://api.duckduckgo.com/?q={quote(user_search)}&format=json&no_html=1&skip_disambig=1")

    # print(json.dumps(response, indent=2))
    
    return response