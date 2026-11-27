from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db
from app.routers import students

@asynccontextmanager
async def lifespan(app: FastAPI):
    # ensure tables exist when the app starts
    init_db()
    yield

app = FastAPI(
    title="Student Portal API",
    description="A REST API for creating, viewing, updating, and deleting student records.",
    version="1.1.0",
    contact={"name": "Tanisa Naskar"},
    lifespan=lifespan,
)

app.include_router(students.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to the Student Portal API.",
        "docs": "/docs",
        "students": "/students",
    }


@app.get("/health", tags=["health"])
def health_check():
    """Report that the API process is running."""
    return {"status": "ok"}
