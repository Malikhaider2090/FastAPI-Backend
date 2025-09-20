from fastapi import FastAPI
from .routers import auth, posts
from .database import engine
from . import models

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI CRUD App",
    description="A FastAPI application with authentication and CRUD operations",
    version="1.0.0"
)

# Include routers
app.include_router(auth.router)
app.include_router(posts.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI CRUD App"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
