from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.issues import Issue

router = APIRouter(prefix="/issues", tags=["issues"])

def list_issues(db: Session):
    return db.query(Issue).all()

@router.get("/")
def get_all_issues(db: Session = Depends(get_db)):
    return list_issues(db)