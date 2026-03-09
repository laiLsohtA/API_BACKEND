from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.infrastructure.database import get_db
from app.schemas.enrollment import EnrollmentCreate
from app.schemas.response import ApiResponse
from app.services.enrollment_service import EnrollmentService

router = APIRouter(prefix="/enrollments", tags=["Matrículas"])


def get_enrollment_service(db: Session = Depends(get_db)) -> EnrollmentService:
    return EnrollmentService(db)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(
    payload: EnrollmentCreate,
    service: EnrollmentService = Depends(get_enrollment_service),
):
    enrollment = service.enroll(payload)
    return ApiResponse(
        success=True,
        message="Matrícula criada com sucesso.",
        data={"id": enrollment.id, "user_id": enrollment.user_id, "course_id": enrollment.course_id},
    )

