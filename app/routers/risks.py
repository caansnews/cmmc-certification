from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.risks import Risk

router = APIRouter(prefix="/risks", tags=["risks"])

def list_risks(db: Session):
    return db.query(Risk).all()

@router.get("/")
def get_all_risks(db: Session = Depends(get_db)):
    return list_risks(db)