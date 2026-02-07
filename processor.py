import chromadb
from chromadb.utils import embedding_functions

class StreamProcessor:
    def __init__(self):
        print("--- Initializing Local AI Model (this may take 30s on first run) ---")
        self.client = chromadb.PersistentClient(path="./lumina_db")
        # Metal/Apple Silicon optimized embedding function
        self.embed_fn = embedding_functions.DefaultEmbeddingFunction()
        self.collection = self.client.get_or_create_collection(
            name="live_stream", 
            embedding_function=self.embed_fn
        )
        print("--- Model Loaded & Ready ---")

    def add_to_index(self, text, metadata):
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[str(metadata['timestamp'])]
        )

    def query(self, user_query):
        # Local search happens here
        results = self.collection.query(query_texts=[user_query], n_results=3)
        return results['documents']