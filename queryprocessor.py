from embedder import embed_user_query
from vectorstore import search_in_pinecone
from llm import query_llm_context


def process_user_query(query: str):
    query_vector = embed_user_query(query)
    matched_chunks = search_in_pinecone(query_vector, top_k = 5, namespace = "")
    generated_response = query_llm_context(query, matched_chunks)
    return generated_response