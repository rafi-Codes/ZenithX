from datetime import datetime
from sqlalchemy import event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import DeclarativeBase
import uuid


class Base(DeclarativeBase):
    """Base class for all database models."""
    pass


def generate_uuid():
    """Generate a UUID string."""
    return str(uuid.uuid4())
