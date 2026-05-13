from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.models.tutor_profile import TutorProfile, SessionFormat
from app.models.tutor_subject import TutorSubject, ProficiencyLevel
from app.models.subject import Subject
from app.models.time_slot import TimeSlot

router = APIRouter()


@router.get("", status_code=status.HTTP_200_OK)
async def search_tutors(
    search: Optional[str] = None,
    subject_id: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    min_rating: Optional[float] = None,
    session_format: Optional[SessionFormat] = None,
    language: Optional[str] = None,
    sort_by: Optional[str] = "relevance",
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Search and discover tutors."""
    # Build query
    query = db.query(TutorProfile).filter(TutorProfile.is_approved == True)
    
    # Apply filters
    if search:
        query = query.join(User).filter(
            User.first_name.ilike(f"%{search}%") |
            User.last_name.ilike(f"%{search}%") |
            TutorProfile.bio.ilike(f"%{search}%")
        )
    
    if subject_id:
        query = query.join(TutorSubject).filter(TutorSubject.subject_id == subject_id)
    
    if min_price is not None:
        query = query.filter(TutorProfile.hourly_rate_cents >= min_price)
    
    if max_price is not None:
        query = query.filter(TutorProfile.hourly_rate_cents <= max_price)
    
    if min_rating is not None:
        query = query.filter(TutorProfile.average_rating >= min_rating)
    
    if session_format:
        query = query.filter(TutorProfile.session_format == session_format)
    
    if language:
        query = query.filter(TutorProfile.languages.contains([language]))
    
    # Apply sorting
    if sort_by == "price_low":
        query = query.order_by(TutorProfile.hourly_rate_cents.asc())
    elif sort_by == "price_high":
        query = query.order_by(TutorProfile.hourly_rate_cents.desc())
    elif sort_by == "rating":
        query = query.order_by(TutorProfile.average_rating.desc())
    elif sort_by == "sessions":
        query = query.order_by(TutorProfile.total_sessions.desc())
    else:
        query = query.order_by(TutorProfile.created_at.desc())
    
    # Pagination
    total = query.count()
    tutors = query.offset((page - 1) * limit).limit(limit).all()
    
    return {
        "tutors": tutors,
        "meta": {
            "page": page,
            "limit": limit,
            "total": total
        }
    }


@router.get("/{tutor_id}", status_code=status.HTTP_200_OK)
async def get_tutor_profile(tutor_id: str, db: Session = Depends(get_db)):
    """Get tutor profile details."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.id == tutor_id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    return {"tutor_profile": tutor_profile}


@router.post("/profile", status_code=status.HTTP_201_CREATED)
async def create_tutor_profile(
    bio: str,
    university: str,
    degree: str,
    graduation_year: int,
    hourly_rate_cents: int,
    session_format: SessionFormat,
    languages: List[str],
    video_intro_url: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create tutor profile."""
    # Check if user already has a tutor profile
    existing_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if existing_profile:
        from app.core.exceptions import ConflictError
        raise ConflictError("User already has a tutor profile")
    
    tutor_profile = TutorProfile(
        user_id=current_user.id,
        bio=bio,
        university=university,
        degree=degree,
        graduation_year=graduation_year,
        hourly_rate_cents=hourly_rate_cents,
        session_format=session_format,
        languages=languages,
        video_intro_url=video_intro_url,
    )
    
    db.add(tutor_profile)
    db.commit()
    db.refresh(tutor_profile)
    
    return {"tutor_profile": tutor_profile}


@router.patch("/profile", status_code=status.HTTP_200_OK)
async def update_tutor_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update tutor profile."""
    # TODO: Implement profile update
    return {"message": "Profile update not yet implemented"}


@router.post("/profile/subjects", status_code=status.HTTP_201_CREATED)
async def add_tutor_subject(
    subject_id: str,
    proficiency_level: ProficiencyLevel = ProficiencyLevel.INTERMEDIATE,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add subject to tutor profile."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    # Check if subject exists
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Subject not found")
    
    tutor_subject = TutorSubject(
        tutor_profile_id=tutor_profile.id,
        subject_id=subject_id,
        proficiency_level=proficiency_level,
    )
    
    db.add(tutor_subject)
    db.commit()
    db.refresh(tutor_subject)
    
    return {"tutor_subject": tutor_subject}


@router.delete("/profile/subjects/{subject_id}", status_code=status.HTTP_200_OK)
async def remove_tutor_subject(
    subject_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Remove subject from tutor profile."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    tutor_subject = db.query(TutorSubject).filter(
        TutorSubject.tutor_profile_id == tutor_profile.id,
        TutorSubject.subject_id == subject_id
    ).first()
    
    if not tutor_subject:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Subject not found in tutor profile")
    
    db.delete(tutor_subject)
    db.commit()
    
    return {"message": "Subject removed successfully"}


@router.post("/profile/time-slots", status_code=status.HTTP_201_CREATED)
async def add_time_slot(
    day_of_week: int,
    start_time: str,
    end_time: str,
    timezone: str = "UTC",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add availability time slot."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    time_slot = TimeSlot(
        tutor_profile_id=tutor_profile.id,
        day_of_week=day_of_week,
        start_time=start_time,
        end_time=end_time,
        timezone=timezone,
    )
    
    db.add(time_slot)
    db.commit()
    db.refresh(time_slot)
    
    return {"time_slot": time_slot}


@router.patch("/profile/time-slots/{slot_id}", status_code=status.HTTP_200_OK)
async def update_time_slot(
    slot_id: str,
    is_available: bool,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update time slot availability."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    time_slot = db.query(TimeSlot).filter(
        TimeSlot.id == slot_id,
        TimeSlot.tutor_profile_id == tutor_profile.id
    ).first()
    
    if not time_slot:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Time slot not found")
    
    time_slot.is_available = is_available
    db.commit()
    db.refresh(time_slot)
    
    return {"time_slot": time_slot}


@router.delete("/profile/time-slots/{slot_id}", status_code=status.HTTP_200_OK)
async def remove_time_slot(
    slot_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Remove time slot."""
    tutor_profile = db.query(TutorProfile).filter(TutorProfile.user_id == current_user.id).first()
    if not tutor_profile:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Tutor profile not found")
    
    time_slot = db.query(TimeSlot).filter(
        TimeSlot.id == slot_id,
        TimeSlot.tutor_profile_id == tutor_profile.id
    ).first()
    
    if not time_slot:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Time slot not found")
    
    db.delete(time_slot)
    db.commit()
    
    return {"message": "Time slot removed successfully"}
