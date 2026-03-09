from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.infrastructure.database import get_db
from app.schemas.response import ApiResponse
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Usuários"])


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    payload: UserCreate,
    service: UserService = Depends(get_user_service),
):
    user = service.create_user(payload)
    return ApiResponse(
        success=True,
        message="Usuário criado com sucesso.",
        data=UserRead.from_orm(user),
    )


@router.get(
    "",
    response_model=ApiResponse,
)
def list_users(service: UserService = Depends(get_user_service)):
    users = service.list_users()
    data = [UserRead.from_orm(u) for u in users]
    return ApiResponse(success=True, message="Lista de usuários encontrada.", data=data)


@router.get(
    "/{user_id}",
    response_model=ApiResponse,
)
def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
):
    user = service.get_user(user_id)
    return ApiResponse(
        success=True,
        message="Usuário encontrado.",
        data=UserRead.from_orm(user),
    )


@router.put(
    "/{user_id}",
    response_model=ApiResponse,
)
def update_user(
    user_id: int,
    payload: UserUpdate,
    service: UserService = Depends(get_user_service),
):
    user = service.update_user(user_id, payload)
    return ApiResponse(
        success=True,
        message="Usuário atualizado com sucesso.",
        data=UserRead.from_orm(user),
    )


@router.delete(
    "/{user_id}",
    response_model=ApiResponse,
)
def delete_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
):
    service.delete_user(user_id)
    return ApiResponse(success=True, message="Usuário removido com sucesso.", data=None)

