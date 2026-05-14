from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.evidence import EvidenceTask

router = APIRouter(prefix="/evidence", tags=["evidence"])

def list_evidence(db: Session):
    return db.query(EvidenceTask).all()

@router.get("/")
def get_all_evidence(db: Session = Depends(get_db)):
    return list_evidence(db)