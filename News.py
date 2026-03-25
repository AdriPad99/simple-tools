import os
from Fetch import fetch
from dotenv import load_dotenv

news_schema = {
    "name": "get_recent_news",
    "description" : "Calls a third party news api that returns back a JSON object that will then be parsed for all english articles",
    "parameters" : {},
    "required" : []
}

async def get_recent_news() -> dict:

    load_dotenv()
    news_api_key = os.getenv("NEWS_API_KEY")

    news_url = f"https://api.mediastack.com/v1/news?access_key={news_api_key}"

    response = await fetch(news_url)

    english_articles = []

    for article in response["data"]:

        if article["language"] == "en":

            english_articles.append(article)

    return {"english_articles": english_articles}