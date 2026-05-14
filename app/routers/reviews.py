from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.reviews import InternalReview

router = APIRouter(prefix="/reviews", tags=["reviews"])

def list_reviews(db: Session):
    return db.query(InternalReview).all()

@router.get("/")
def get_all_reviews(db: Session = Depends(get_db)):
    return list_reviews(db)