from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID, TIME
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base, generate_uuid


class TimeSlot(Base):
    __tablename__ = "time_slots"

    id = Column(UUID(as_uuid=True), primary_key=True, default=generate_uuid)
    tutor_profile_id = Column(UUID(as_uuid=True), ForeignKey("tutor_profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    day_of_week = Column(Integer, nullable=False, index=True)  # 0=Sunday, 6=Saturday
    start_time = Column(TIME, nullable=False)
    end_time = Column(TIME, nullable=False)
    is_available = Column(Boolean, default=True)
    timezone = Column(String(50), default="UTC")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    tutor_profile = relationship("TutorProfile", back_populates="time_slots")
    bookings = relationship("Booking", back_populates="time_slot")

    __table_args__ = (
        CheckConstraint("day_of_week >= 0 AND day_of_week <= 6", name="check_day_of_week_range"),
    )

    def __repr__(self):
        return f"<TimeSlot(id={self.id}, day_of_week={self.day_of_week}, start_time={self.start_time})>"
