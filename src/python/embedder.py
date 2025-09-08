from openai import OpenAI
from dotenv import load_dotenv
import os
from typing import List

load_dotenv()  # Load environment variables from a .env file if present
openai_api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=openai_api_key)
EMBEDDING_MODEL = "text-embedding-3-small" # 1536-dimesional vectors

def embed_chunks(chunks: List[str]) -> List[List[float]]:
    """Generate embeddings for a list of text chunks using OpenAI's API."""
    embeddings = []
    for chunk in chunks:
        response = client.embeddings.create(
            input=chunk,
            model=EMBEDDING_MODEL
        )
        embeddings.append(response.data[0].embedding)
    print(f"Embedded 2:", embeddings[0][:1])
    return embeddings

def embed_user_query(query: str) -> List[float]:
    """Generate an embedding for a user query using OpenAI's API."""
    response = client.embeddings.create(
        input=query,
        model=EMBEDDING_MODEL
    )
    print(f"Embedded 1:", response.data[0].embedding[:1])
    return response.data[0].embedding