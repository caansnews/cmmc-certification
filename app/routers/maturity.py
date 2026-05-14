from fastapi import APIRouter, Request, Depends
from app.db import get_db
from app.templates_singleton import templates
from app.routers._safe_sql import safe_count

router = APIRouter(prefix="/ui/maturity", tags=["maturity"])

@router.get("/")
def ui_maturity(request: Request, db=Depends(get_db)):

    # Level 1
    level1_total = safe_count(db, "controls", "level = 1")
    level1_implemented = safe_count(db, "controls", "level = 1 AND implemented = 1")
    level1_percent = round((level1_implemented / level1_total) * 100, 2) if level1_total else 0

    # Level 2
    level2_total = safe_count(db, "controls", "level = 2")
    level2_implemented = safe_count(db, "controls", "level = 2 AND implemented = 1")
    level2_percent = round((level2_implemented / level2_total) * 100, 2) if level2_total else 0

    # Level 3
    level3_total = safe_count(db, "controls", "level = 3")
    level3_implemented = safe_count(db, "controls", "level = 3 AND implemented = 1")
    level3_percent = round((level3_implemented / level3_total) * 100, 2) if level3_total else 0

    return templates.TemplateResponse(
        request,
        "maturity.html",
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