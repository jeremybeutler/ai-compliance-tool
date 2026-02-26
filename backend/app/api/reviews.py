from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.review import Review
from app.models.requirement import Requirement
from app.schemas.review import ReviewCreate, ReviewOut

router = APIRouter(prefix="/reviews", tags=["reviews"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[ReviewOut])
def get_all_reviews(db: Session = Depends(get_db)):
    return db.query(Review).order_by(Review.reviewed_at.desc()).all()

@router.post("/", response_model=ReviewOut)
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    # Ensure requirement exists
    requirement = db.query(Requirement).filter(
        Requirement.id == review.requirement_id
    ).first()

    if not requirement:
        raise HTTPException(
            status_code=404,
            detail="Requirement not found"
        )
    r = Review(
        requirement_id=review.requirement_id,
        status=review.status,
        rationale=review.rationale
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    return r

@router.get("/requirement/{requirement_id}", response_model=list[ReviewOut])
def get_reviews(requirement_id: int, db: Session = Depends(get_db)):
    return (
        db.query(Review)
        .filter(Review.requirement_id == requirement_id)
        .order_by(Review.reviewed_at.desc())
        .all()
    )