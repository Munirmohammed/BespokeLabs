import asyncio
import random
import httpx
from loguru import logger

class ChaosAgent:
    def __init__(self, target: str, probability: float):
        self.target = target
        self.probability = probability

    async def inject_faults(self):
        logger.info(f"ChaosAgent initialized with {self.probability*100}% fault probability.")
        async with httpx.AsyncClient() as client:
            while True:
                if random.random() < self.probability:
                    logger.warning(f"Injecting latency/fault into {self.target}!")
                    # Simulating a fault request
                    try:
                        await client.post(f"{self.target}/fault", json={"corrupt": True}, timeout=2.0)
                    except Exception as e:
                        logger.error(f"Fault injection failed or timed out: {e}")
                await asyncio.sleep(random.uniform(1.0, 3.0))
