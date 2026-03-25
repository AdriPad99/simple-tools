import anthropic
import instructor
import os
from typing import Literal
from dotenv import load_dotenv
from WeatherResponseModel import WeatherResponseModel
from NewsResponseModel import NewsResponseModel
from SearchResponseModel import SearchResponseModel
from DecidingResponseModel import DecidingResponseModel
from FallbackResponseModel import FallbackResponseModel
from SummarizingResponseModel import SummarizingResponseModel

async def prompt_claude(prompt: str, chat_history: list[dict], tool: Literal["search", "news", "weather", "deciding", "fallback", "summarizing"]) -> str:

    load_dotenv()
    claude_api_key = os.getenv("ANTHROPIC_API_KEY")

    claude = instructor.from_anthropic(anthropic.AsyncAnthropic(api_key=claude_api_key))

    MODEL = "claude-sonnet-4-5-20250929"

    response_mod = ""

    if tool.lower() == "search":

        response_mod = SearchResponseModel

    elif tool.lower() == "news":

        response_mod = NewsResponseModel

    elif tool.lower() == "weather":

        response_mod = WeatherResponseModel

    elif tool.lower() == "deciding":

        response_mod = DecidingResponseModel

    elif tool.lower() == "fallback":

        response_mod = FallbackResponseModel

    elif tool.lower() == "summarizing":

        response_mod = SummarizingResponseModel

    chat_history.append({
        "role": "user",
        "content": prompt
    })

    response = await claude.messages.create(
        model=MODEL,
        messages=chat_history,
        max_tokens=8096,
        response_model=response_mod
    )

    return response