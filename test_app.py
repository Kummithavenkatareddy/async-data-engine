import asyncio
import aiohttp
import datetime
from app.services.aggregator import get_city_data

async def test():
    async with aiohttp.ClientSession() as session:
        city = "Nellore"
        start = datetime.datetime.now()
        data = await get_city_data(city, session)
        end = datetime.datetime.now()
        duration = end - start
        
        print(f"\nFetching real-time data from multiple APIs concurrently completed in: {duration.total_seconds():.2f} seconds")
        
        print("\n--- Aggregated Results ---")
        print(f"Location: {data.get('location')}")
        print(f"Weather:  {data.get('weather')}")
        
        crypto_data = data.get('crypto', {})
        print(f"Crypto:   {crypto_data.get('coin', 'N/A')} value is {crypto_data.get('value', 'N/A')} INR")
        
        print("\nTop News Headlines:")
        news_summary = data.get('news', {})
        for i in range(len(news_summary)):
            print(f"- {news_summary[i]}")

if __name__ == "__main__":
    asyncio.run(test())
