FROM python:3.12-slim

WORKDIR /app

# Ensure curl and basic utils are present
RUN apt-get update && apt-get install -y --no-install-recommends \
    sqlite3 \
    && rm -rf /var/lib/apt/lists/*

# Copy the app files into the container
COPY . /app/

# Setup the data directory
RUN mkdir -p /app/data

CMD ["tail", "-f", "/dev/null"]
