import asyncio
import aiohttp
import logging
import datetime
from app.services.aggregator import get_city_data
from app.clients.weather import WeatherClient
from app.clients.crypto import CryptoClient
from app.clients.news import NewsClient

async def main():
    try:
        async with aiohttp.ClientSession() as session:
            try:
                city = input("Enter a city name to get details about weather, crypto and news: ")
                start = datetime.datetime.now()
                data = await get_city_data(city, session)
                end = datetime.datetime.now()
                duration = end - start
                
                print(f"\nFetching real-time data from multiple APIs concurrently completed in: {duration.total_seconds():.2f} seconds")
                
                weather = WeatherClient(session)
                crypto = CryptoClient(session)
                news = NewsClient(session)

                start = datetime.datetime.now()
                await weather.get_weather(city)
                await crypto.get_crypto(city)
                await news.get_news(city)
                end = datetime.datetime.now()
                duration = end - start

                print(f"\nFetching real-time data from multiple APIs without concurrency completed in: {duration.total_seconds():.2f} seconds")

                print("\n--- Aggregated Results ---")
                print(f"Location: {data.get('location')}")
                print(f"Weather:  {data.get('weather')}")
                
                crypto_data = data.get('crypto', {})
                print(f"Crypto:   {crypto_data.get('coin', 'N/A')} value is {crypto_data.get('value', 'N/A')} INR")
                
                print("\nTop News Headlines:")
                news_summary = data.get('news', {})
                for i in range(len(news_summary)):
                    print(f"- {news_summary[i]}")
                    
            except Exception as e:
                print("Error Occurred during processing: ", e)
    except aiohttp.ClientConnectionError:
        logging.info("Internet Connection error. Please try again.")
    except aiohttp.ConnectionTimeoutError:
        logging.error("Connection Timedout. Please check your internet connection.")
    except Exception as e:
        logging.error("Unexpected Error occurred.", exc_info=True)

if __name__ == "__main__":
    asyncio.run(main())