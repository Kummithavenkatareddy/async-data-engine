from app.http_client.http_client import AsyncHTTPClient
from app.config.settings import NEWS_API_KEY
class NewsClient:
    def __init__(self, session):
        self.http = AsyncHTTPClient(session)

    async def get_news(self, city):
        url = f"https://newsapi.org/v2/everything?q={city}&apiKey={NEWS_API_KEY}"
        return await self.http.get(url)