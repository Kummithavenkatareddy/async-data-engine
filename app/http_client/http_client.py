import aiohttp
import asyncio
import time

class RateLimiter:
    """Token bucket rate limiter for 5 requests per second."""
    def __init__(self, rate: int = 5, per: float = 1.0):
        self.rate = rate
        self.per = per
        self.allowance = rate
        self.last_check = time.time()
        self.lock = asyncio.Lock()

    async def acquire(self):
        """Acquire permission to make a request."""
        async with self.lock:
            now = time.time()
            time_passed = now - self.last_check
            self.last_check = now
            
            # Add tokens back based on time passed
            self.allowance += time_passed * (self.rate / self.per)
            
            # Cap allowance at the rate limit
            if self.allowance > self.rate:
                self.allowance = self.rate
            
            # If we don't have allowance, wait
            if self.allowance < 1.0:
                sleep_time = (1.0 - self.allowance) * (self.per / self.rate)
                await asyncio.sleep(sleep_time)
                self.allowance = 0.0
            else:
                self.allowance -= 1.0


class AsyncHTTPClient:
    _rate_limiter = RateLimiter(rate=5, per=1.0)
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session

    async def get(self, url: str):
        await self._rate_limiter.acquire()
        async with self.session.get(url) as response:
            return await response.json()
