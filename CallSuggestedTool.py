from InstantSearch import get_duckduckgo_instant_search_result
from WikiSearch import get_wiki_search_result
from DDGSearch import get_web_search_results
from Weather import get_weather_forecast
from News import get_recent_news
from PromptClaude import prompt_claude

async def call_suggested_tool(claude_response: dict) -> dict:

    if claude_response["tool"] == "get_weather_forecast":

        response = await get_weather_forecast()

        return response
    
    elif claude_response["tool"] == "get_recent_news":
    
        response = await get_recent_news()

        return response
    
    elif claude_response["tool"] == "get_duckduckgo_instant_search_result":

        response = await get_duckduckgo_instant_search_result(claude_response["parameters"]["user_search"])

        if response["Abstract"] == "":

            prompt = f"""Answer the provided prompt below in the form of a JSON object:

            <prompt>
                {claude_response["parameters"]["user_search"]}
            </prompt>
            """

            response = await prompt_claude(prompt, [], 'fallback')

            return response

        return response

    elif claude_response["tool"] == "get_web_search_results":

        response = get_web_search_results(claude_response["parameters"]["user_input"])

        return response

    elif claude_response["tool"] == "get_wiki_search_result":

        response = await get_wiki_search_result(claude_response["parameters"]["user_input"])

        return response