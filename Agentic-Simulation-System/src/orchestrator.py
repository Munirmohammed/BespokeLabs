import asyncio
from loguru import logger
from .agents.chaos_agent import ChaosAgent
from .agents.load_agent import LoadAgent

class Orchestrator:
    def __init__(self, config: dict):
        self.config = config
        self.load_agent = LoadAgent(config.get("target_url"), config.get("concurrency"))
        self.chaos_agent = ChaosAgent(config.get("target_url"), config.get("chaos_probability"))

    async def run_simulation(self):
        logger.info("Starting Multi-Agent Stress Test Simulation")
        load_task = asyncio.create_task(self.load_agent.start_attack())
        chaos_task = asyncio.create_task(self.chaos_agent.inject_faults())
        
        await asyncio.gather(load_task, chaos_task)
        logger.info("Simulation Completed Successfully.")
