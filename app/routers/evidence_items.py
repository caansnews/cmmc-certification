from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.evidence_items import EvidenceTaskItem

router = APIRouter(prefix="/evidence_items", tags=["evidence_items"])

def list_evidence_items(db: Session):
    return db.query(EvidenceTaskItem).all()

@router.get("/")
def get_all_evidence_items(db: Session = Depends(get_db)):
    return list_evidence_items(db)