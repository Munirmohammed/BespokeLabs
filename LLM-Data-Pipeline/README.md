# Enterprise LLM Data Pipeline

A scalable ETL pipeline and RAG (Retrieval-Augmented Generation) API that handles ingestion of 
unstructured data into Pinecone for a highly available customer support bot. Handles 10k+ daily queries.

## Architecture
- **Data Pipeline (Python)**: Extracts data from Confluence/Jira/PDFs, chunks via LangChain, computes embeddings using `sentence-transformers`, loads into Pinecone.
- **Support Bot API (Node.js)**: Express.js REST API providing semantic search endpoints integrated with Pinecone and OpenAI.

## Tech Stack
- **Backend**: Node.js, Express, TypeScript, Redis (Bull queue)
- **ETL**: Python, LangChain, Pinecone, Pandas
- **Infrastructure**: Docker, Docker Compose
