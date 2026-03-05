from db.models import LogEntry

def parse_logfile(filepath, chunk_size=50):
    chunks = []
    current_chunk = []

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(" - ", 2)
            # Bug: Does not elegantly handle malformed logs
            entry = LogEntry(timestamp=parts[0], level=parts[1], message=parts[2])
            current_chunk.append(entry)

            if len(current_chunk) >= chunk_size:
                chunks.append(current_chunk)
                current_chunk = []

    if current_chunk:
        chunks.append(current_chunk)

    return chunks
