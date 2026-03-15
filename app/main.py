import asyncio
import aiohttp
from app.services.aggregator import get_city_data

async def main():
    async with aiohttp.ClientSession() as session:
        data = await get_city_data("Bangalore",session)
        for k,v in data.items():
            print(k, " : ", v)

if __name__ == "__main__":
    asyncio.run(main())