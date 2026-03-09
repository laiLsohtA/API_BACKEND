from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "StudyManager API"
    database_url: str = "sqlite:///./studymanager.db"

    class Config:
        env_file = ".env"


settings = Settings()

