from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/bookings/{booking_id}", status_code=status.HTTP_200_OK)
async def get_booking_messages(
    booking_id: str,
    page: int = 1,
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get messages for a booking."""
    # TODO: Implement message retrieval
    return {"message": "Message retrieval not yet implemented"}


@router.post("/bookings/{booking_id}", status_code=status.HTTP_201_CREATED)
async def send_message(
    booking_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Send a message."""
    # TODO: Implement message sending
    return {"message": "Message sending not yet implemented"}


@router.patch("/{message_id}/read", status_code=status.HTTP_200_OK)
async def mark_message_read(
    message_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Mark message as read."""
    # TODO: Implement message read status update
    return {"message": "Message read status update not yet implemented"}
