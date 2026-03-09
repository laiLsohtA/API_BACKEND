from sqlalchemy.orm import Session, joinedload

from app.core.exceptions import BusinessRuleError, EntityNotFoundError
from app.models import Course, Enrollment, User
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.user_repository import UserRepository
from app.schemas.course import CourseRead
from app.schemas.enrollment import EnrollmentCreate, UserWithCourses
from app.schemas.user import UserRead


class EnrollmentService:
    def __init__(self, db: Session):
        self.db = db
        self.enrollment_repo = EnrollmentRepository(db)
        self.user_repo = UserRepository(db)

    def enroll(self, data: EnrollmentCreate) -> Enrollment:
        user = self.user_repo.get_by_id(data.user_id)
        if not user:
            raise EntityNotFoundError("Usuário", data.user_id)

        course = self.db.query(Course).filter(Course.id == data.course_id).first()
        if not course:
            raise EntityNotFoundError("Curso", data.course_id)

        if self.enrollment_repo.get_by_user_and_course(data.user_id, data.course_id):
            raise BusinessRuleError("Usuário já está matriculado neste curso.")

        enrollment = Enrollment(user_id=data.user_id, course_id=data.course_id)
        return self.enrollment_repo.create(enrollment)

    def get_user_courses(self, user_id: int) -> UserWithCourses:
        query_user = (
            self.db.query(User)
            .options(joinedload(User.enrollments).joinedload(Enrollment.course))
            .filter(User.id == user_id)
        )
        user = query_user.first()
        if not user:
            raise EntityNotFoundError("Usuário", user_id)

        user_schema = UserRead.from_orm(user)
        courses_schema = [
            CourseRead.from_orm(enrollment.course) for enrollment in user.enrollments
        ]

        return UserWithCourses(user=user_schema, courses=courses_schema)

