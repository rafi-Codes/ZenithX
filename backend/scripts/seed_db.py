#!/usr/bin/env python3
"""
Seed script to populate the database with sample data.
Creates 10 sample tutors across 5 subjects.
"""

import sys
import os
from datetime import datetime, timedelta

# Add the parent directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal, engine
from app.db.base import Base
from app.models.user import User, UserRole
from app.models.tutor_profile import TutorProfile, SessionFormat
from app.models.subject import Subject
from app.models.tutor_subject import TutorSubject, ProficiencyLevel
from app.models.time_slot import TimeSlot
from app.core.security import get_password_hash


def seed_subjects(db: Session):
    """Create sample subjects."""
    subjects_data = [
        {"name": "MATH 101", "category": "Mathematics", "description": "Calculus I"},
        {"name": "MATH 201", "category": "Mathematics", "description": "Calculus II"},
        {"name": "PHYS 101", "category": "Physics", "description": "Introductory Physics"},
        {"name": "CHEM 101", "category": "Chemistry", "description": "General Chemistry"},
        {"name": "CS 101", "category": "Computer Science", "description": "Introduction to Programming"},
    ]

    for subject_data in subjects_data:
        existing = db.query(Subject).filter(Subject.name == subject_data["name"]).first()
        if not existing:
            subject = Subject(**subject_data)
            db.add(subject)
    
    db.commit()
    print("✓ Subjects seeded")


def seed_tutors(db: Session):
    """Create 10 sample tutors."""
    tutors_data = [
        {
            "email": "tutor1@example.com",
            "first_name": "Sarah",
            "last_name": "Johnson",
            "bio": "Experienced math tutor with 5 years of teaching calculus and algebra.",
            "university": "MIT",
            "degree": "BS Mathematics",
            "graduation_year": 2020,
            "hourly_rate_cents": 5000,
            "session_format": SessionFormat.ONLINE,
            "languages": ["English"],
            "subjects": ["MATH 101", "MATH 201"],
        },
        {
            "email": "tutor2@example.com",
            "first_name": "Michael",
            "last_name": "Chen",
            "bio": "Physics PhD student passionate about making complex concepts simple.",
            "university": "Stanford",
            "degree": "MS Physics",
            "graduation_year": 2021,
            "hourly_rate_cents": 6000,
            "session_format": SessionFormat.BOTH,
            "languages": ["English", "Mandarin"],
            "subjects": ["PHYS 101"],
        },
        {
            "email": "tutor3@example.com",
            "first_name": "Emily",
            "last_name": "Rodriguez",
            "bio": "Chemistry major with a knack for organic chemistry explanations.",
            "university": "UC Berkeley",
            "degree": "BS Chemistry",
            "graduation_year": 2022,
            "hourly_rate_cents": 4500,
            "session_format": SessionFormat.ONLINE,
            "languages": ["English", "Spanish"],
            "subjects": ["CHEM 101"],
        },
        {
            "email": "tutor4@example.com",
            "first_name": "David",
            "last_name": "Kim",
            "bio": "Software engineer at Google teaching programming fundamentals.",
            "university": "Carnegie Mellon",
            "degree": "BS Computer Science",
            "graduation_year": 2019,
            "hourly_rate_cents": 7500,
            "session_format": SessionFormat.ONLINE,
            "languages": ["English", "Korean"],
            "subjects": ["CS 101"],
        },
        {
            "email": "tutor5@example.com",
            "first_name": "Jessica",
            "last_name": "Williams",
            "bio": "Mathematics graduate student specializing in calculus and statistics.",
            "university": "Harvard",
            "degree": "MS Mathematics",
            "graduation_year": 2023,
            "hourly_rate_cents": 5500,
            "session_format": SessionFormat.BOTH,
            "languages": ["English"],
            "subjects": ["MATH 101", "MATH 201"],
        },
        {
            "email": "tutor6@example.com",
            "first_name": "Alex",
            "last_name": "Thompson",
            "bio": "Physics tutor with experience teaching high school and college students.",
            "university": "Caltech",
            "degree": "BS Physics",
            "graduation_year": 2021,
            "hourly_rate_cents": 6500,
            "session_format": SessionFormat.IN_PERSON,
            "languages": ["English"],
            "subjects": ["PHYS 101"],
        },
        {
            "email": "tutor7@example.com",
            "first_name": "Maria",
            "last_name": "Garcia",
            "bio": "Chemistry tutor with lab experience and patient teaching style.",
            "university": "UCLA",
            "degree": "BS Chemistry",
            "graduation_year": 2022,
            "hourly_rate_cents": 4800,
            "session_format": SessionFormat.ONLINE,
            "languages": ["English", "Spanish"],
            "subjects": ["CHEM 101"],
        },
        {
            "email": "tutor8@example.com",
            "first_name": "James",
            "last_name": "Wilson",
            "bio": "Full-stack developer teaching web development and programming.",
            "university": "University of Washington",
            "degree": "BS Computer Science",
            "graduation_year": 2020,
            "hourly_rate_cents": 7000,
            "session_format": SessionFormat.BOTH,
            "languages": ["English"],
            "subjects": ["CS 101"],
        },
        {
            "email": "tutor9@example.com",
            "first_name": "Sophie",
            "last_name": "Martin",
            "bio": "Mathematics tutor with experience in both calculus and algebra.",
            "university": "Princeton",
            "degree": "BS Mathematics",
            "graduation_year": 2022,
            "hourly_rate_cents": 5200,
            "session_format": SessionFormat.ONLINE,
            "languages": ["English", "French"],
            "subjects": ["MATH 101", "MATH 201"],
        },
        {
            "email": "tutor10@example.com",
            "first_name": "Ryan",
            "last_name": "Patel",
            "bio": "Physics and math double major tutoring both subjects.",
            "university": "Yale",
            "degree": "BS Physics and Mathematics",
            "graduation_year": 2023,
            "hourly_rate_cents": 5800,
            "session_format": SessionFormat.BOTH,
            "languages": ["English", "Hindi"],
            "subjects": ["PHYS 101", "MATH 101"],
        },
    ]

    for tutor_data in tutors_data:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == tutor_data["email"]).first()
        if existing_user:
            continue

        # Create user
        user = User(
            email=tutor_data["email"],
            password_hash=get_password_hash("password123"),
            first_name=tutor_data["first_name"],
            last_name=tutor_data["last_name"],
            role=UserRole.TUTOR,
            is_email_verified=True,
            is_active=True,
        )
        db.add(user)
        db.flush()

        # Create tutor profile
        tutor_profile = TutorProfile(
            user_id=user.id,
            bio=tutor_data["bio"],
            university=tutor_data["university"],
            degree=tutor_data["degree"],
            graduation_year=tutor_data["graduation_year"],
            hourly_rate_cents=tutor_data["hourly_rate_cents"],
            session_format=tutor_data["session_format"],
            languages=tutor_data["languages"],
            is_approved=True,
            total_sessions=0,
        )
        db.add(tutor_profile)
        db.flush()

        # Add subjects
        for subject_name in tutor_data["subjects"]:
            subject = db.query(Subject).filter(Subject.name == subject_name).first()
            if subject:
                tutor_subject = TutorSubject(
                    tutor_profile_id=tutor_profile.id,
                    subject_id=subject.id,
                    proficiency_level=ProficiencyLevel.EXPERT,
                )
                db.add(tutor_subject)

        # Add time slots (Monday-Friday, 9AM-5PM)
        for day in range(1, 6):  # Monday=1 to Friday=5
            time_slot = TimeSlot(
                tutor_profile_id=tutor_profile.id,
                day_of_week=day,
                start_time="09:00:00",
                end_time="17:00:00",
                is_available=True,
                timezone="America/New_York",
            )
            db.add(time_slot)

    db.commit()
    print("✓ Tutors seeded")


def seed_students(db: Session):
    """Create sample students."""
    students_data = [
        {"email": "student1@example.com", "first_name": "John", "last_name": "Doe"},
        {"email": "student2@example.com", "first_name": "Jane", "last_name": "Smith"},
    ]

    for student_data in students_data:
        existing = db.query(User).filter(User.email == student_data["email"]).first()
        if not existing:
            user = User(
                email=student_data["email"],
                password_hash=get_password_hash("password123"),
                first_name=student_data["first_name"],
                last_name=student_data["last_name"],
                role=UserRole.STUDENT,
                is_email_verified=True,
                is_active=True,
            )
            db.add(user)

    db.commit()
    print("✓ Students seeded")


def main():
    """Main seeding function."""
    print("Starting database seeding...")
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        seed_subjects(db)
        seed_tutors(db)
        seed_students(db)
        print("\n✅ Database seeding completed successfully!")
    except Exception as e:
        print(f"\n❌ Error during seeding: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    main()
