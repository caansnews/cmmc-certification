from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.policies import Policy

router = APIRouter(prefix="/policies", tags=["policies"])

def list_policies(db: Session):
    return db.query(Policy).all()

@router.get("/")
def get_all_policies(db: Session = Depends(get_db)):
    return list_policies(db)