from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, TIME
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.db.base import Base, generate_uuid


class BookingStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    NO_SHOW = "no_show"


class SessionFormat(str, enum.Enum):
    ONLINE = "online"
    IN_PERSON = "in_person"


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=generate_uuid)
    student_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    tutor_profile_id = Column(UUID(as_uuid=True), ForeignKey("tutor_profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    time_slot_id = Column(UUID(as_uuid=True), ForeignKey("time_slots.id", ondelete="SET NULL"), nullable=False, index=True)
    scheduled_date = Column(DateTime, nullable=False, index=True)
    scheduled_time = Column(TIME, nullable=False)
    duration_minutes = Column(Integer, nullable=False, default=60)
    status = Column(Enum(BookingStatus), nullable=False, default=BookingStatus.PENDING, index=True)
    session_format = Column(Enum(SessionFormat), nullable=False)
    meeting_link = Column(String(500))
    location = Column(String(255))
    notes = Column(Text)
    cancellation_reason = Column(Text)
    cancelled_at = Column(DateTime(timezone=True))
    cancelled_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    student = relationship("User", foreign_keys=[student_id])
    tutor_profile = relationship("TutorProfile", back_populates="bookings")
    time_slot = relationship("TimeSlot", back_populates="bookings")
    review = relationship("Review", back_populates="booking", uselist=False)
    messages = relationship("Message", back_populates="booking", cascade="all, delete-orphan")
    payment = relationship("Payment", back_populates="booking", uselist=False)

    def __repr__(self):
        return f"<Booking(id={self.id}, status={self.status}, scheduled_date={self.scheduled_date})>"
