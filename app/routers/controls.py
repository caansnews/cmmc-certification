from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.controls import Control

router = APIRouter(prefix="/controls", tags=["controls"])

def list_controls(db: Session):
    return db.query(Control).all()

@router.get("/")
def get_all_controls(db: Session = Depends(get_db)):
    return list_controls(db)