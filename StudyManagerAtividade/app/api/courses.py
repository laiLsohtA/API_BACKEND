from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.infrastructure.database import get_db
from app.schemas.course import CourseCreate, CourseRead, CourseUpdate
from app.schemas.response import ApiResponse
from app.services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["Cursos"])


def get_course_service(db: Session = Depends(get_db)) -> CourseService:
    return CourseService(db)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_course(
    payload: CourseCreate,
    service: CourseService = Depends(get_course_service),
):
    course = service.create_course(payload)
    return ApiResponse(
        success=True,
        message="Curso criado com sucesso.",
        data=CourseRead.from_orm(course),
    )


@router.get(
    "",
    response_model=ApiResponse,
)
def list_courses(service: CourseService = Depends(get_course_service)):
    courses = service.list_courses()
    data = [CourseRead.from_orm(c) for c in courses]
    return ApiResponse(success=True, message="Lista de cursos encontrada.", data=data)


@router.get(
    "/{course_id}",
    response_model=ApiResponse,
)
def get_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
):
    course = service.get_course(course_id)
    return ApiResponse(
        success=True,
        message="Curso encontrado.",
        data=CourseRead.from_orm(course),
    )


@router.put(
    "/{course_id}",
    response_model=ApiResponse,
)
def update_course(
    course_id: int,
    payload: CourseUpdate,
    service: CourseService = Depends(get_course_service),
):
    course = service.update_course(course_id, payload)
    return ApiResponse(
        success=True,
        message="Curso atualizado com sucesso.",
        data=CourseRead.from_orm(course),
    )


@router.delete(
    "/{course_id}",
    response_model=ApiResponse,
)
def delete_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
):
    service.delete_course(course_id)
    return ApiResponse(success=True, message="Curso removido com sucesso.", data=None)

