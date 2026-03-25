import aiohttp

async def fetch(url: str) -> dict:

    headers = {"User-Agent": "simple-tools-project/1.0 (educational project)"}

    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url) as response:

            if response.status >= 400:
                return None

            return await response.json(content_type=None)