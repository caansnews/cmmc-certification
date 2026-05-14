from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.training import TrainingRecord

router = APIRouter(prefix="/training", tags=["training"])

def list_training(db: Session):
    return db.query(TrainingRecord).all()

@router.get("/")
def get_all_training(db: Session = Depends(get_db)):
    return list_training(db)