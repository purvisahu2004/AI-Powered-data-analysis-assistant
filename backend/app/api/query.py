
from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.rag.llm.query_service import answer_database_question


router = APIRouter(
    prefix="/api/query",
    tags=["AI Data Assistant"]
)


class QueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=2,
        max_length=1000
    )


@router.post("/")
def ask_database_question(request: QueryRequest):

    result = answer_database_question(request.question)

    return result
