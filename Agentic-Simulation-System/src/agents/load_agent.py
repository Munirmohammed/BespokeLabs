import asyncio
import httpx
from loguru import logger
from prometheus_client import Counter

request_counter = Counter('simulation_requests_total', 'Total simulated requests')

class LoadAgent:
    def __init__(self, target: str, concurrency: int):
        self.target = target
        self.concurrency = concurrency

    async def worker(self, client: httpx.AsyncClient):
        while True:
            try:
                resp = await client.get(self.target)
                request_counter.inc()
                if resp.status_code >= 400:
                    logger.warning(f"LoadAgent received {resp.status_code}")
            except Exception:
                pass
            await asyncio.sleep(0.1)

    async def start_attack(self):
        logger.info(f"LoadAgent starting {self.concurrency} concurrent workers targeting {self.target}.")
        async with httpx.AsyncClient() as client:
            workers = [asyncio.create_task(self.worker(client)) for _ in range(self.concurrency)]
            await asyncio.gather(*workers)
