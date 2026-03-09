from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleError, EntityNotFoundError
from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def list_users(self) -> list[User]:
        return self.repo.list_all()

    def get_user(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise EntityNotFoundError("Usuário", user_id)
        return user

    def create_user(self, data: UserCreate) -> User:
        if self.repo.get_by_email(data.email):
            raise BusinessRuleError("Já existe um usuário cadastrado com esse e-mail.")

        user = User(name=data.name, email=data.email)
        return self.repo.create(user)

    def update_user(self, user_id: int, data: UserUpdate) -> User:
        user = self.get_user(user_id)

        if data.name is not None:
            user.name = data.name

        return self.repo.save(user)

    def delete_user(self, user_id: int) -> None:
        user = self.get_user(user_id)
        self.repo.delete(user)

