from pydantic import BaseModel, Field


class CourseBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=150)
    description: str | None = None
    workload: int = Field(..., gt=0, description="Carga horária em horas")


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    title: str | None = Field(None, min_length=2, max_length=150)
    description: str | None = None
    workload: int | None = Field(None, gt=0)


class CourseRead(CourseBase):
    id: int

    class Config:
        from_attributes = True

