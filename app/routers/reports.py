from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.controls import Control
from app.models.ssp_poam import POAM
from app.models.evidence import EvidenceTask

router = APIRouter(prefix='/reports', tags=['reports'])

@router.get('/dashboard')
def dashboard(level: int = 2, db: Session = Depends(get_db)):
    total_controls = db.query(Control).filter(Control.cmmc_level == level).count()
    open_poams = db.query(POAM).filter(POAM.status != 'closed').count()
    open_evidence = db.query(EvidenceTask).filter(EvidenceTask.status != 'completed').count()
    return {
        'level': level,
        'total_controls': total_controls,
        'open_poams': open_poams,
        'open_evidence_tasks': open_evidence,
    }