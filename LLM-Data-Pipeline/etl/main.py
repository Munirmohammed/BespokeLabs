import os
from pinecone import Pinecone
from src.extractor import DocumentExtractor
from src.chunker import SemanticChunker
from src.embeddings import get_embeddings
from loguru import logger
from dotenv import load_dotenv

load_dotenv()

def run_pipeline():
    logger.info("Starting ETL Pipeline...")
    extractor = DocumentExtractor("data/raw")
    documents = extractor.extract_all()
    
    chunker = SemanticChunker(chunk_size=1000, overlap=100)
    chunks = chunker.split_documents(documents)
    
    logger.info(f"Generated {len(chunks)} chunks. Generating embeddings...")
    vectors = []
    for i, chunk in enumerate(chunks):
        emb = get_embeddings(chunk.text)
        vectors.append({"id": f"chunk_{i}", "values": emb, "metadata": {"text": chunk.text, "source": chunk.metadata["source"]}})
        
    pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
    index = pc.Index(os.environ["PINECONE_INDEX"])
    
    # Upsert in batches
    batch_size = 100
    for i in range(0, len(vectors), batch_size):
        index.upsert(vectors=vectors[i:i+batch_size])
    
    logger.info("ETL Pipeline completed successfully! Data loaded to Pinecone.")

if __name__ == "__main__":
    run_pipeline()
