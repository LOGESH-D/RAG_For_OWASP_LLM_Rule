from fastapi import FastAPI
from rag_routes import rag_router

app = FastAPI()

app.include_router(
    rag_router,
    prefix="/api",
    tags=["Rag Chat Bot"]
)