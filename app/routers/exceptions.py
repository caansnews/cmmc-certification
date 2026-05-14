from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.exceptions import PolicyException

router = APIRouter(prefix="/exceptions", tags=["exceptions"])

def list_exceptions(db: Session):
    return db.query(PolicyException).all()

@router.get("/")
def get_all_exceptions(db: Session = Depends(get_db)):
    return list_exceptions(db)