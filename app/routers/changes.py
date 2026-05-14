from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.changes import ChangeRecord

router = APIRouter(prefix="/changes", tags=["changes"])

def list_changes(db: Session):
    return db.query(ChangeRecord).all()

@router.get("/")
def get_all_changes(db: Session = Depends(get_db)):
    return list_changes(db)