from fastapi import APIRouter, Request, Depends
from app.db import get_db
from app.templates_singleton import templates
from app.routers._safe_sql import safe_count

router = APIRouter(prefix="/ui/dashboard", tags=["dashboard"])

@router.get("/")
def ui_dashboard(request: Request, db=Depends(get_db)):

    metrics = {
        "Total Controls": safe_count(db, "controls"),
        "Total Policies": safe_count(db, "policies"),
        "Evidence Items": safe_count(db, "evidence_items"),
        "Open Risks": safe_count(db, "risks", "status='open'"),
        "Vendors": safe_count(db, "vendors"),
        "Training Records": safe_count(db, "training"),
    }

    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {"metrics": metrics}
    )