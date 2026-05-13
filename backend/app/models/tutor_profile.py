from sqlalchemy import Column, String, Integer, Boolean, DateTime, Enum, Numeric, Text, ForeignKey, ARRAY
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.db.base import Base, generate_uuid


class SessionFormat(str, enum.Enum):
    ONLINE = "online"
    IN_PERSON = "in_person"
    BOTH = "both"


class TutorProfile(Base):
    __tablename__ = "tutor_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=generate_uuid)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    bio = Column(Text)
    university = Column(String(255))
    degree = Column(String(255))
    graduation_year = Column(Integer)
    hourly_rate_cents = Column(Integer, nullable=False)
    session_format = Column(Enum(SessionFormat), nullable=False, default=SessionFormat.ONLINE)
    video_intro_url = Column(String(500))
    languages = Column(ARRAY(String), default=list)
    is_approved = Column(Boolean, default=False, index=True)
    total_sessions = Column(Integer, default=0)
    average_rating = Column(Numeric(3, 2))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", backref="tutor_profile")
    tutor_subjects = relationship("TutorSubject", back_populates="tutor_profile", cascade="all, delete-orphan")
    time_slots = relationship("TimeSlot", back_populates="tutor_profile", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="tutor_profile")
    reviews = relationship("Review", back_populates="tutor_profile")

    def __repr__(self):
        return f"<TutorProfile(id={self.id}, user_id={self.user_id}, hourly_rate_cents={self.hourly_rate_cents})>"
