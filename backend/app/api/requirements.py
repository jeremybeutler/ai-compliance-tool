from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload
from app.core.database import SessionLocal
from app.models.requirement import Requirement
from app.schemas.requirement import RequirementRead

router = APIRouter(prefix="/requirements", tags=["requirements"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[RequirementRead])
def list_requirements(db: Session = Depends(get_db)):
    requirements = (
        db.query(Requirement)
        .options(joinedload(Requirement.framework))
        .all()
    )
    return requirements