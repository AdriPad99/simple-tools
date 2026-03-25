import asyncio
import json
from Weather import get_weather_forecast, weather_schema
from News import get_recent_news, news_schema
from InstantSearch import get_duckduckgo_instant_search_result, get_duckduckgo_instant_search_result_schema
from WikiSearch import get_wiki_search_result, get_wiki_search_result_schema
from DDGSearch import get_web_search_results, get_web_search_results_schema
from PromptClaude import prompt_claude
from CallSuggestedTool import call_suggested_tool

async def main():

    # chat history array
    chat_history = []

    # tools object that contains the name of the tools and their associated handler and schema in an object
    TOOLS = {
        "get_weather_forecast": {
            "handler": get_weather_forecast,
            "description": weather_schema["description"]
        },
        "get_recent_news": {
            "handler": get_recent_news,
            "description": news_schema["description"]
        },
        "get_duckduckgo_instant_search_result": {
            "handler": get_duckduckgo_instant_search_result,
            "description": get_duckduckgo_instant_search_result_schema["description"],
            "parameters": get_duckduckgo_instant_search_result_schema["parameters"],
            "required": get_duckduckgo_instant_search_result_schema["required"]
        },
        "get_wiki_search_result": {
            "handler": get_wiki_search_result,
            "description": get_wiki_search_result_schema["description"],
            "parameters": get_wiki_search_result_schema["parameters"],
            "required": get_wiki_search_result_schema["required"]
        },
        "get_web_search_results": {
            "handler": get_web_search_results,
            "description": get_web_search_results_schema["description"],
            "parameters": get_web_search_results_schema["parameters"],
            "required": get_web_search_results_schema["required"]
        }
    }
    # tools selection prompt
    tools_prompt = """
    You are a helpful assistant that can make use of tools.
    You are going to be provided with the prompt of the user and given a set of tools and their descriptions I want you to pick the best tool for the given users scenario.

    Below is the user provided input:

    <user_input>
        {user_input}
    </user_input>

    Below is the list of tools you have access to with their handlers and descriptions:
    <tools>
        {tools}
    </tools>
    """

    # result prompt
    result_prompt = """
    You are a helpful assistant that can take JSON objects and convert them into user-friendly descriptions that are easy to read.
    I am going to provide you with a JSON object provided by an API and I want you to convert it into a document that's user friendly.

    <JSON>
        {json_obj}
    </JSON>
    """

    # while loop
    while True:
        # get prompt from user or inform on how to quit
        user_input = input("What can I help you with? (type 'exit' to exit): ")
        # if user chooses to quit
        if user_input.lower() == "exit":

            # break out of while loop
            break

        # format the tools prompt to fit the user input
        current_prompt = tools_prompt.format(user_input=user_input, tools=TOOLS)

        # prompt claude passing in the prompt and chat history to get what appropriate tool should be used
        # outputs a 'name' which is the handler the LLM wants to use
        # outputs a 'params' object, which is the params it would like to use with the handler
        decision = await prompt_claude(current_prompt, [], "deciding")

        # convert tool to object
        tool = {"tool": decision.name, "parameters": decision.params}

        # grab the response of the called tool
        tool_response = await call_suggested_tool(tool)

        # format prompt to transform LLM response data
        final_prompt = result_prompt.format(json_obj=tool_response)

        # pass tool call response and output result to user
        summary = await prompt_claude(final_prompt,[],'summarizing')

        print(summary.summary)

asyncio.run(main())