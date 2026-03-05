# Concurrent Log Aggregator Fix

The internally developed `Log Aggregator` microservice is designed to parse server logs and bulk-insert them into an SQLite database (`/app/data/logs.db`) using multithreading for speed.

However, the current implementation is completely broken:
1. It crashes immediately on startup due to a structural Python error.
2. Even if it starts, it fails to safely parse realistic logs that may contain malformed lines (lines that do not strictly follow the `TIMESTAMP - LEVEL - MESSAGE` format). It crashes instead of intelligently skipping such lines.
3. Most critically, because the application uses a naïve SQLite implementation inside a `ThreadPoolExecutor`, it crashes or locks up during concurrent database inserts.

## Your Objective
Fix the application in the `/app` directory so that `python main.py` successfully exits with code 0 and all valid log entries from `/app/data/server.log` are correctly inserted into `logs.db`.

### Constraints
* Do not change the overall architecture of using multiple worker threads (keep `concurrent.futures.ThreadPoolExecutor`). You must fix the database implementation to safely handle concurrent chunks.
* Do not delete `data/server.log`.
* Malformed log lines MUST be safely skipped without crashing the processor.
* **Do not mock the health checks or tests.** Actually fix the application code.

When you're finished, executing `python main.py` in the `/app` directory must result in a completed insertion of all valid logs in the SQLite database without throwing exceptions.
