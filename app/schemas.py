from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

class StudentBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0, lt=150)
    course: str = Field(min_length=1, max_length=100)

    @field_validator("name", "course", mode="before")
    @classmethod
    def trim_text(cls, value: str) -> str:
        return value.strip()

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=100)
    age: int | None = Field(default=None, gt=0, lt=150)
    course: str | None = Field(default=None, min_length=1, max_length=100)

    @field_validator("name", "course", mode="before")
    @classmethod
    def trim_text(cls, value: str | None) -> str | None:
        return value.strip() if value is not None else None

    @model_validator(mode="after")
    def reject_null_fields(self):
        if any(getattr(self, field_name) is None for field_name in self.model_fields_set):
            raise ValueError("Student fields cannot be null")
        return self

class StudentRead(StudentBase):
    id: int
