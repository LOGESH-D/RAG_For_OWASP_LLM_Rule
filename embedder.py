from openai import OpenAI
from dotenv import load_dotenv
import os
from typing import List

load_dotenv()

llm_client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
embedding_model = os.getenv("OPENAI_EMBED_MODEL")

def embed_chunks(chunks: List[str]) -> List[List[float]]:
    embeddings = []
    for chunk in chunks:
        res = llm_client.embedding.create(
            input = chunk,
            model = embedding_model
        )
        embeddings.append(res.data[0].embedding)
    return embeddings

def embed_user_query(query: str) -> List[float]:
    res = llm_client.embedding.create(
        input = query,
        model = embedding_model
    )
    return res.data[0].embedding