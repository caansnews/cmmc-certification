from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.ssp_poam import SSP

router = APIRouter(prefix="/ssp_poam", tags=["ssp_poam"])

def list_ssp_poam(db: Session):
    return db.query(SSP).all()

@router.get("/")
def get_all_ssp_poam(db: Session = Depends(get_db)):
    return list_ssp_poam(db)