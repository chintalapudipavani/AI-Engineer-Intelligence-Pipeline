import asyncio, random
import aiohttp

class AsyncCrawler:
    def __init__(self, concurrency=20, retries=4):
        self.sem = asyncio.Semaphore(concurrency)
        self.retries = retries

    async def fetch(self, session, url):
        async with self.sem:
            for attempt in range(self.retries):
                try:
                    async with session.get(
                        url, timeout=aiohttp.ClientTimeout(total=20),
                        headers={"User-Agent":"AI-Engineer-Demo/1.0"}) as r:
                        if r.status == 429:
                            raise RuntimeError("429 rate limited")
                        if r.status >= 500:
                            raise RuntimeError(f"server error {r.status}")
                        r.raise_for_status()
                        return await r.text()
                except Exception:
                    if attempt == self.retries - 1:
                        raise
                    await asyncio.sleep((2 ** attempt) + random.uniform(0, .5))

    async def fetch_many(self, urls):
        async with aiohttp.ClientSession() as session:
            return await asyncio.gather(*(self.fetch(session,u) for u in urls), return_exceptions=True)
