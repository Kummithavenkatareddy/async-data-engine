from app.http_client.http_client import AsyncHTTPClient
from app.config.settings import WEATHER_API_KEY

class WeatherClient:
    def __init__(self,session):
        self.http=AsyncHTTPClient(session)
    async def get_weather(self,city):
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&apikey={WEATHER_API_KEY}&units=metric"
        return await self.http.get(url)