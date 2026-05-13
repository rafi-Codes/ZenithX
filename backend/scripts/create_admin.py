#!/usr/bin/env python3
"""
Script to create an admin user.
"""

import sys
import os

# Add the parent directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.user import User, UserRole
from app.core.security import get_password_hash


def create_admin(email: str, password: str):
    """Create an admin user."""
    db = SessionLocal()
    
    try:
        # Check if admin already exists
        existing = db.query(User).filter(User.email == email).first()
        if existing:
            print(f"Admin user with email {email} already exists.")
            return
        
        # Create admin user
        admin = User(
            email=email,
            password_hash=get_password_hash(password),
            first_name="Admin",
            last_name="User",
            role=UserRole.ADMIN,
            is_email_verified=True,
            is_active=True,
        )
        db.add(admin)
        db.commit()
        
        print(f"✅ Admin user created successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Create an admin user")
    parser.add_argument("--email", required=True, help="Admin email")
    parser.add_argument("--password", required=True, help="Admin password")
    
    args = parser.parse_args()
    
    create_admin(args.email, args.password)
