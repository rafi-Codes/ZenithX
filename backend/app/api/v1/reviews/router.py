from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.user import User

router = APIRouter()


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_review(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a review (student only, after booking completion)."""
    # TODO: Implement review creation
    return {"message": "Review creation not yet implemented"}


@router.get("/tutors/{tutor_id}", status_code=status.HTTP_200_OK)
async def get_tutor_reviews(
    tutor_id: str,
    page: int = 1,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get tutor's reviews."""
    # TODO: Implement tutor reviews retrieval
    return {"message": "Tutor reviews not yet implemented"}
