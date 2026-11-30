from fastapi import APIRouter
from app.schemas.query import QueryRequest, QueryResponse
from app.services.rag_service import ask_rag

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
def ask_question(request: QueryRequest):
    answer = ask_rag(request.question)
    return QueryResponse(answer=answer)