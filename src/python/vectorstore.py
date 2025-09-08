from pinecone import Pinecone
import os
from dotenv import load_dotenv
from typing import List

load_dotenv()  # Load environment variables from a .env file if present

pinecone_client = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pinecone_client.Index(os.getenv("PINECONE_INDEX_NAME"))

def store_in_pinecone(chunks: List[str], embeddings: List[List[float]], namespace: str = ""):
    vector_to_upsert = []
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        vector_data = {
            "id": f"chunk-{i}",
            "values": embedding,
            "metadata": {"text": chunk, "chunk_index": i}
        }
        vector_to_upsert.append(vector_data)

    batch_size = 100
    for i in range(0, len(vector_to_upsert), batch_size):
        batch = vector_to_upsert[i:i + batch_size]
        index.upsert(vectors=batch, namespace=namespace)


def search_in_pinecone(query_vector: List[float], top_k: int = 4, namespace: str = ""):
    response = index.query(
        vector=query_vector,
        top_k=top_k,
        include_metadata=True,
        namespace=namespace
    )

    print(f"Found {len(response.matches)} matches")
    matched_chunks = []
    for match in response.matches:
        print(f"Score: {match.score}, Text: {match.metadata['text'][:50]}...")
        matched_chunks.append(match.metadata.get('text',""))
    return matched_chunks