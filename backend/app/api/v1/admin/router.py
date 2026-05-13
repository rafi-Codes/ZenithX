from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_admin
from app.models.user import User

router = APIRouter()


@router.get("/users", status_code=status.HTTP_200_OK)
async def list_users(
    page: int = 1,
    limit: int = 50,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """List all users (admin only)."""
    # TODO: Implement user listing for admin
    return {"message": "Admin user listing not yet implemented"}


@router.patch("/tutors/{tutor_id}/approve", status_code=status.HTTP_200_OK)
async def approve_tutor(
    tutor_id: str,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Approve tutor profile (admin only)."""
    # TODO: Implement tutor approval
    return {"message": "Tutor approval not yet implemented"}


@router.patch("/tutors/{tutor_id}/reject", status_code=status.HTTP_200_OK)
async def reject_tutor(
    tutor_id: str,
    reason: str,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Reject tutor profile (admin only)."""
    # TODO: Implement tutor rejection
    return {"message": "Tutor rejection not yet implemented"}


@router.get("/analytics", status_code=status.HTTP_200_OK)
async def get_analytics(
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Get platform analytics (admin only)."""
    # TODO: Implement analytics retrieval
    return {"message": "Analytics retrieval not yet implemented"}
