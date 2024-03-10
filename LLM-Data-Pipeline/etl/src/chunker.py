from langchain.text_splitter import RecursiveCharacterTextSplitter

class SemanticChunker:
    def __init__(self, chunk_size=1000, overlap=100):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        
    def split_documents(self, documents):
        # Simplified abstraction
        return self.splitter.create_documents([doc["text"] for doc in documents], metadatas=[doc["meta"] for doc in documents])
