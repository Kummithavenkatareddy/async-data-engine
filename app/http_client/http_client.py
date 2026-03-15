import aiohttp

class AsyncHTTPClient:
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session

    async def get(self, url: str):
        async with self.session.get(url) as response:
            return await response.json()
