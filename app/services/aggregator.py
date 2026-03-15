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
    
    weather_data = results[0]
    crypto_data = results[1]
    news_data = results[2]

    weather_summary= weather_data['weather']
    crypto_summary= crypto_data
    news_articles= news_data['articles']
    news_summary = news_articles[0]

    return {
        "location" : city,
        "weather" : weather_summary,
        "crypto" : crypto_summary,
        "news" : news_summary
    }