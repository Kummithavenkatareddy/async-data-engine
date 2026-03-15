import asyncio
from app.clients.weather import WeatherClient
from app.clients.crypto import CryptoClient
from app.clients.news import NewsClient


async def  get_city_data(city : str, session):
    weather = WeatherClient(session)
    crypto = CryptoClient(session)
    news = NewsClient(session)

    results= await asyncio.gather(
        weather.get_weather(city),
        crypto.get_crypto(city),
        news.get_news(city)
        )
    
    return {
        "location" : city,
        "weather" : results[0],
        "crypto" : results[1],
        "news" : results[2]
    }