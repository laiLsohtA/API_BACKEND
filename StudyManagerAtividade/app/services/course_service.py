from sqlalchemy.orm import Session

from app.core.exceptions import EntityNotFoundError
from app.models import Course
from app.repositories.course_repository import CourseRepository
from app.schemas.course import CourseCreate, CourseUpdate


class CourseService:
    def __init__(self, db: Session):
        self.repo = CourseRepository(db)

    def list_courses(self) -> list[Course]:
        return self.repo.list_all()

    def get_course(self, course_id: int) -> Course:
        course = self.repo.get_by_id(course_id)
        if not course:
            raise EntityNotFoundError("Curso", course_id)
        return course

    def create_course(self, data: CourseCreate) -> Course:
        course = Course(
            title=data.title,
            description=data.description,
            workload=data.workload,
        )
        return self.repo.create(course)

    def update_course(self, course_id: int, data: CourseUpdate) -> Course:
        course = self.get_course(course_id)

        if data.title is not None:
            course.title = data.title
        if data.description is not None:
            course.description = data.description
        if data.workload is not None:
            course.workload = data.workload

        return self.repo.save(course)

    def delete_course(self, course_id: int) -> None:
        course = self.get_course(course_id)
        self.repo.delete(course)

