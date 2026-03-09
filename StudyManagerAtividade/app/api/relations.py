from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.infrastructure.database import get_db
from app.schemas.response import ApiResponse
from app.services.enrollment_service import EnrollmentService

router = APIRouter(tags=["Consultas relacionais"])


def get_enrollment_service(db: Session = Depends(get_db)) -> EnrollmentService:
    return EnrollmentService(db)


@router.get(
    "/users/{user_id}/courses",
    response_model=ApiResponse,
)
def get_user_courses(
    user_id: int,
    service: EnrollmentService = Depends(get_enrollment_service),
):
    result = service.get_user_courses(user_id)
    return ApiResponse(
        success=True,
        message="Cursos do usuário encontrados.",
        data=result.dict(),
    )

