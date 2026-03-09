from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api import courses, enrollments, relations, users
from app.core.config import settings
from app.core.exceptions import BusinessRuleError, EntityNotFoundError
from app.infrastructure.database import Base, engine


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        description="API para gerenciamento de usuários, cursos e matrículas (StudyManager API).",
        version="1.0.0",
    )

    Base.metadata.create_all(bind=engine)

    app.include_router(users.router)
    app.include_router(courses.router)
    app.include_router(enrollments.router)
    app.include_router(relations.router)

    register_exception_handlers(app)

    return app


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(EntityNotFoundError)
    async def not_found_exception_handler(
        request: Request, exc: EntityNotFoundError
    ):
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": str(exc),
                "data": None,
            },
        )

    @app.exception_handler(BusinessRuleError)
    async def business_rule_exception_handler(
        request: Request, exc: BusinessRuleError
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": str(exc),
                "data": None,
            },
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "Erro interno do servidor.",
                "data": None,
            },
        )


app = create_app()

