# Agentic Simulation System

A multi-agent framework built in Python for stress-testing distributed microservices.
Reduces QA time by simulating complex user interactions, concurrent high loads, and chaotic failure injections.

## Features
- **Orchestrator Agent**: Coordinates test scenarios and monitors system health.
- **Load Generation Agent**: Simulates thousands of concurrent HTTP requests using `httpx` and `asyncio`.
- **Chaos Agent**: Injects latency, corrupts payloads, and simulates network failures intelligently.
- **Metrics Collection**: Exposes metrics for Prometheus/Grafana.

## Setup
```bash
poetry install
poetry run python main.py --config config/test_scenario.yaml
```
