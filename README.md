# Simple Tools Project

A Claude-powered CLI assistant that uses tool selection to answer user queries. Given a prompt, Claude picks the best tool from a set of API integrations, calls it, and returns a human-readable summary.

## How It Works

1. The user enters a prompt in the terminal
2. Claude (`claude-sonnet-4-5`) receives the prompt alongside descriptions of all available tools and picks the most appropriate one
3. The selected tool is called with any necessary parameters
4. The raw API response is passed back to Claude to be summarized into a clean, readable answer
5. The summary is printed to the terminal

## Tools

| Tool | Description |
|---|---|
| `get_weather_forecast` | Auto-detects location via IP and fetches a weekly forecast (temperature, rain, wind) using Open-Meteo |
| `get_recent_news` | Fetches the latest English-language news articles via Mediastack |
| `get_duckduckgo_instant_search_result` | Fast lookup for direct answers, calculations, conversions, and entity facts via the DuckDuckGo Instant Answer API |
| `get_web_search_results` | Returns 3 web search results via DuckDuckGo — used when multiple sources are needed |
| `get_wiki_search_result` | Fetches a Wikipedia summary for well-documented topics, people, places, or concepts |

If the DuckDuckGo instant search returns no result, Claude falls back to answering the question directly.

## Setup

**1. Clone and create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` and fill in your API keys:
```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
NEWS_API_KEY=your_news_api_key_here
```

- Get an Anthropic API key at [console.anthropic.com](https://console.anthropic.com)
- Get a Mediastack API key at [mediastack.com](https://mediastack.com)

**4. Run**
```bash
python main.py
```

## Usage

```
What can I help you with? (type 'exit' to exit): What's the weather like this week?
What can I help you with? (type 'exit' to exit): Who is Marie Curie?
What can I help you with? (type 'exit' to exit): What's in the news today?
What can I help you with? (type 'exit' to exit): exit
```

