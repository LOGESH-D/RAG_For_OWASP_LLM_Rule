from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm_client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
model = os.getenv("OPENAI_LLM_MODEL")

def query_llm_context(query: str, context: str):
    system_prompt = """You are a helpful assistent"""
    res = llm_client.chat.completions.create(
        model = model,
        messages = [
            {"role": "system", "context": system_prompt},
            {"role": "user", "context": f"Query: {query}\n\n Context:\n{context}"}
        ],
        temperature = 0.7,
    )
    return res.choices[0].message.content