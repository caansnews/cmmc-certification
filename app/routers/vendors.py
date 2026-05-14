from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.vendors import Vendor

router = APIRouter(prefix="/vendors", tags=["vendors"])

def list_vendors(db: Session):
    return db.query(Vendor).all()

@router.get("/")
def get_all_vendors(db: Session = Depends(get_db)):
    return list_vendors(db)