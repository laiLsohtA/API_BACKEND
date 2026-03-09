from datetime import datetime

from pydantic import BaseModel

from app.schemas.course import CourseRead
from app.schemas.user import UserRead


class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int


class EnrollmentRead(BaseModel):
    id: int
    user_id: int
    course_id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True


class UserWithCourses(BaseModel):
    user: UserRead
    courses: list[CourseRead]

