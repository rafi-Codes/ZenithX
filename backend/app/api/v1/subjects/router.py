from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.core.deps import get_db
from app.models.subject import Subject

router = APIRouter()


@router.get("", status_code=200)
async def list_subjects(
    category: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """List all available subjects."""
    query = db.query(Subject)
    
    if category:
        query = query.filter(Subject.category == category)
    
    if search:
        query = query.filter(Subject.name.ilike(f"%{search}%"))
    
    subjects = query.all()
    
    return {"subjects": subjects}
