from sqlalchemy import Column, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.db.base import Base, generate_uuid


class ProficiencyLevel(str, enum.Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class TutorSubject(Base):
    __tablename__ = "tutor_subjects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=generate_uuid)
    tutor_profile_id = Column(UUID(as_uuid=True), ForeignKey("tutor_profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    subject_id = Column(UUID(as_uuid=True), ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False, index=True)
    proficiency_level = Column(Enum(ProficiencyLevel), default=ProficiencyLevel.INTERMEDIATE)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    tutor_profile = relationship("TutorProfile", back_populates="tutor_subjects")
    subject = relationship("Subject")

    def __repr__(self):
        return f"<TutorSubject(id={self.id}, tutor_profile_id={self.tutor_profile_id}, subject_id={self.subject_id})>"
