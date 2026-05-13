from fastapi import APIRouter
from app.api.v1 import auth, users, tutors, subjects, bookings, reviews, messages, admin

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(tutors.router, prefix="/tutors", tags=["Tutors"])
api_router.include_router(subjects.router, prefix="/subjects", tags=["Subjects"])
api_router.include_router(bookings.router, prefix="/bookings", tags=["Bookings"])
api_router.include_router(reviews.router, prefix="/reviews", tags=["Reviews"])
api_router.include_router(messages.router, prefix="/messages", tags=["Messages"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
