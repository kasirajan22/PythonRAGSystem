from embedder import embed_user_query
from vectorstore import search_in_pinecone
from llm import query_llm_with_context

def process_user_query(query: str):

    query_vector = embed_user_query(query)

    matched_chunks = search_in_pinecone(query_vector)

    llmrespnse = query_llm_with_context(query, matched_chunks)
    print (f"LLM Response: {llmrespnse}")

if __name__ == "__main__":
    user_query = "what is the min and max experience required?"
    process_user_query(user_query)