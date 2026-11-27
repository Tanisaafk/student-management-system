from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import Student
from app.schemas import StudentCreate, StudentRead, StudentUpdate

router = APIRouter(prefix="/students", tags=["students"])

# Create
@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(student_in: StudentCreate, session: Session = Depends(get_session)):
    """Create a new student."""
    student = Student.model_validate(student_in)
    session.add(student)
    session.commit()
    session.refresh(student)
    return student

# Read
@router.get("", response_model=list[StudentRead])
def list_students(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    session: Session = Depends(get_session),
):
    """List students with simple pagination (skip / limit)."""
    statement = select(Student).offset(skip).limit(limit)
    students = session.exec(statement).all()
    return students

# Read single
@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: int, session: Session = Depends(get_session)):
    """Get a single student by ID."""
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# Update
@router.put("/{student_id}", response_model=StudentRead)
def replace_student(student_id: int, student_in: StudentCreate, session: Session = Depends(get_session)):
    """Replace (PUT) the whole student record."""
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.name = student_in.name
    student.age = student_in.age
    student.course = student_in.course
    session.add(student)
    session.commit()
    session.refresh(student)
    return student

# Partial Update
@router.patch("/{student_id}", response_model=StudentRead)
def update_student(student_id: int, student_in: StudentUpdate, session: Session = Depends(get_session)):
    """Partial update (PATCH); only provided fields are updated."""
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student_data = student_in.model_dump(exclude_unset=True)
    if not student_data:
        raise HTTPException(status_code=422, detail="Provide at least one field to update")
    for key, value in student_data.items():
        setattr(student, key, value)
    session.add(student)
    session.commit()
    session.refresh(student)
    return student

# Delete
@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, session: Session = Depends(get_session)):
    """Delete a student."""
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    session.delete(student)
    session.commit()
    return
