from rag_schema import ChatRequest, ChatResponse
from fastapi import APIRouter

from queryprocessor import process_user_query

router = APIRouter()

@router.post("/chat", response_model = ChatResponse)
async def chat_endpoint(request: ChatRequest):
    user_query = request.query
    res = process_user_query(user_query)
    return ChatResponse(response = res)