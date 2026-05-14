from fastapi import APIRouter, Request, Depends
from sqlalchemy import text
from app.db import get_db
from app.templates_singleton import templates

router = APIRouter(prefix="/ui/readiness", tags=["readiness"])

def safe_count(db, query):
    try:
        return db.execute(text(query)).scalar() or 0
    except Exception:
        return 0

@router.get("/")
def ui_readiness(request: Request, db=Depends(get_db)):

    # Level 1 (17 controls)
    level1_total = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 1")
    level1_implemented = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 1 AND implemented = 1")
    level1_percent = round((level1_implemented / level1_total) * 100, 2) if level1_total else 0

    # Level 2 (110 controls)
    level2_total = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 2")
    level2_implemented = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 2 AND implemented = 1")
    level2_percent = round((level2_implemented / level2_total) * 100, 2) if level2_total else 0

    # Level 3 (130 controls)
    level3_total = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 3")
    level3_implemented = safe_count(db, "SELECT COUNT(*) FROM controls WHERE level = 3 AND implemented = 1")
    level3_percent = round((level3_implemented / level3_total) * 100, 2) if level3_total else 0

    return templates.TemplateResponse(
        request,
        "readiness.html",
        {
            "level1_total": level1_total,
            "level1_implemented": level1_implemented,
            "level1_percent": level1_percent,

            "level2_total": level2_total,
            "level2_implemented": level2_implemented,
            "level2_percent": level2_percent,

            "level3_total": level3_total,
            "level3_implemented": level3_implemented,
            "level3_percent": level3_percent,
        }
    )