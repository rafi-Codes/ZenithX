from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current user profile."""
    return UserResponse.model_validate(current_user)


@router.patch("/me", response_model=UserResponse)
async def update_current_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update current user profile."""
    update_data = user_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    db.commit()
    db.refresh(current_user)
    
    return UserResponse.model_validate(current_user)


@router.post("/me/avatar", status_code=status.HTTP_200_OK)
async def upload_profile_photo(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Upload profile photo."""
    # TODO: Implement S3 file upload
    return {"message": "Profile photo upload not yet implemented"}


@router.post("/me/fcm-token", status_code=status.HTTP_200_OK)
async def register_fcm_token(
    fcm_device_token: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Register FCM device token for push notifications."""
    current_user.fcm_device_token = fcm_device_token
    db.commit()
    
    return {"message": "FCM token registered successfully"}
