from app.http_client.http_client import AsyncHTTPClient

class CryptoClient:
    def __init__(self, session):
        self.http = AsyncHTTPClient(session)

    async def get_crypto(self, city):
        url = f"https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=inr"
        return await self.http.get(url)