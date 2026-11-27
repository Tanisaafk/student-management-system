from sqlmodel import Field, SQLModel

class Student(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, min_length=1, max_length=100)
    age: int = Field(gt=0, lt=150)
    course: str = Field(min_length=1, max_length=100)
