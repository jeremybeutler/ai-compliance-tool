from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base

from app.models.framework import Framework
from app.models.requirement import Requirement
from app.api import requirements, reviews

app = FastAPI(title="Compliance Tool API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Base.metadata.create_all(bind=engine)

app.include_router(requirements.router)
app.include_router(reviews.router)

@app.get("/health")
def health():
    return {"status": "ok"}

