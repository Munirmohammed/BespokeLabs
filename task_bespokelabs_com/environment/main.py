import os
import concurrent.futures
from parser import parse_logfile
from db.setup import init_db
from db.operations import insert_logs

def main():
    print("Starting Log Processor...")
    init_db()

    # Process logs in chunks of 50
    log_file = "data/server.log"
    if not os.path.exists(log_file):
        print(f"Log file {log_file} not found.")
        return

    chunks = parse_logfile(log_file, chunk_size=50)

    successful = 0
    # Process concurrent chunks
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(insert_logs, chunk): chunk for chunk in chunks}
        for future in concurrent.futures.as_completed(futures):
            try:
                successful += future.result()
            except Exception as e:
                print(f"Error processing chunk: {e}")
                # We raise here because a silent failure means data loss
                raise e

    print(f"Successfully processed {successful} logs.")

if __name__ == "__main__":
    main()
