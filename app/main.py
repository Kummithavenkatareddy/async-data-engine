import asyncio
import aiohttp
import logging
from app.services.aggregator import get_city_data

async def main():
    try:
        async with aiohttp.ClientSession() as session:
            try:
                city = input("Enter a city name to get details about weather, crypto and news : ")
                data = await get_city_data(city,session)
                for k,v in data.items():
                    if isinstance(v, dict):
                        for x,y in v.items():
                            print(x , " : ", y)
                            print()
                    else:
                        print(k, " : ", v)
            except Exception as e:
                print("Error Occured : ", e)
    except aiohttp.ClientConnectionError:
        logging.info("Internet Connection error. Please try again.")
    except aiohttp.ConnectionTimeoutError:
        logging.error("Connection Timedout. Please check your internet connection.")
    except Exception as e:
        logging.error("Unexpected Error occured .", e)
    finally:
        print("Execution Completed")
if __name__ == "__main__":
    asyncio.run(main())