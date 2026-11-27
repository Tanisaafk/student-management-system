from pydantic import BaseModel, ConfigDict, Field

class StudentBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0, lt=150)
    course: str = Field(min_length=1, max_length=100)

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=100)
    age: int | None = Field(default=None, gt=0, lt=150)
    course: str | None = Field(default=None, min_length=1, max_length=100)

class StudentRead(StudentBase):
    id: int
