from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams
from sentence_transformers import SentenceTransformer
import os

# Initialize Qdrant client
client = QdrantClient("http://localhost:6333")
encoder = SentenceTransformer('all-MiniLM-L6-v2')

COLLECTION_NAME = "corax_notes"
VECTOR_SIZE = 384  # Size of embeddings from all-MiniLM-L6-v2

def init_collection():
    """Initialize the vector collection if it doesn't exist"""
    try:
        client.get_collection(COLLECTION_NAME)
    except:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE)
        )

def store(text, metadata=None):
    """Store text with its embedding vector in Qdrant"""
    init_collection()
    
    # Generate embedding
    vector = encoder.encode(text).tolist()
    
    # Store in Qdrant
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[{
            "id": hash(text),  # Simple hash as ID
            "vector": vector,
            "payload": {
                "text": text,
                **(metadata or {})
            }
        }]
    )

def search(query, limit=5):
    """Search for similar texts using semantic search"""
    init_collection()
    
    # Generate query embedding
    query_vector = encoder.encode(query).tolist()
    
    # Search in Qdrant
    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=limit
    )
    
    return [{"text": hit.payload["text"], **hit.payload} for hit in results]
