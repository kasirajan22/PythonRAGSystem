from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from a .env file if present

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def query_llm_with_context(query: str, context: str):
    system_context = """You are a helpful assistant that provides accurate information based on the provided context. 
    use the context to answer the user's question. If the context does not contain the answer, respond with "I don't know"."""

    response = client.chat.completions.create(
        model="gpt-4.1-nano",
        messages=[
            {"role": "system", "content": system_context},
            {"role": "user", "content": f"Query: {query}\n\nContext:\n{context}"}
        ],
        temperature=0.4
    )
    return response.choices[0].message.content