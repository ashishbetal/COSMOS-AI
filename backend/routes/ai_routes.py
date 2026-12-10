from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.ai import AIRequest
from services.cosmos_service import process_request

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/generate-policy")
def generate_policy(
    request: AIRequest,
    db: Session = Depends(get_db)
):
    return process_request(request.prompt, db)