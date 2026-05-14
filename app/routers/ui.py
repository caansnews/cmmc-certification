from fastapi import APIRouter, Request, Depends
from app.db import get_db
from app.templates_singleton import templates

router = APIRouter(prefix="/ui", tags=["ui"])

@router.get("/")
def ui_home(request: Request):
    return templates.TemplateResponse(request, "home.html")


@router.get("/changes")
def ui_changes(request: Request, db=Depends(get_db)):
    from app.routers.changes import list_changes
    items = list_changes(db)
    return templates.TemplateResponse(request, "changes.html", {"items": items})


@router.get("/controls")
def ui_controls(request: Request, db=Depends(get_db)):
    from app.routers.controls import list_controls
    items = list_controls(db)
    return templates.TemplateResponse(request, "controls.html", {"items": items})


@router.get("/evidence")
def ui_evidence(request: Request, db=Depends(get_db)):
    from app.routers.evidence import list_evidence
    items = list_evidence(db)
    return templates.TemplateResponse(request, "evidence.html", {"items": items})


@router.get("/evidence_items")
def ui_evidence_items(request: Request, db=Depends(get_db)):
    from app.routers.evidence_items import list_evidence_items
    items = list_evidence_items(db)
    return templates.TemplateResponse(request, "evidence_items.html", {"items": items})


@router.get("/exceptions")
def ui_exceptions(request: Request, db=Depends(get_db)):
    from app.routers.exceptions import list_exceptions
    items = list_exceptions(db)
    return templates.TemplateResponse(request, "exceptions.html", {"items": items})


@router.get("/issues")
def ui_issues(request: Request, db=Depends(get_db)):
    from app.routers.issues import list_issues
    items = list_issues(db)
    return templates.TemplateResponse(request, "issues.html", {"items": items})


@router.get("/policies")
def ui_policies(request: Request, db=Depends(get_db)):
    from app.routers.policies import list_policies
    items = list_policies(db)
    return templates.TemplateResponse(request, "policies.html", {"items": items})


@router.get("/reports")
def ui_reports(request: Request, db=Depends(get_db)):
    from app.routers.reports import list_reports
    items = list_reports(db)
    return templates.TemplateResponse(request, "reports.html", {"items": items})


@router.get("/reviews")
def ui_reviews(request: Request, db=Depends(get_db)):
    from app.routers.reviews import list_reviews
    items = list_reviews(db)
    return templates.TemplateResponse(request, "reviews.html", {"items": items})


@router.get("/risks")
def ui_risks(request: Request, db=Depends(get_db)):
    from app.routers.risks import list_risks
    items = list_risks(db)
    return templates.TemplateResponse(request, "risks.html", {"items": items})


@router.get("/ssp_poam")
def ui_ssp_poam(request: Request, db=Depends(get_db)):
    from app.routers.ssp_poam import list_ssp_poam
    items = list_ssp_poam(db)
    return templates.TemplateResponse(request, "ssp_poam.html", {"items": items})


@router.get("/training")
def ui_training(request: Request, db=Depends(get_db)):
    from app.routers.training import list_training
    items = list_training(db)
    return templates.TemplateResponse(request, "training.html", {"items": items})


@router.get("/vendors")
def ui_vendors(request: Request, db=Depends(get_db)):
    from app.routers.vendors import list_vendors
    items = list_vendors(db)
    return templates.TemplateResponse(request, "vendors.html", {"items": items})

@router.get("/dashboard")
def ui_dashboard_redirect(request: Request):
    from fastapi.responses import RedirectResponse
    return RedirectResponse("/ui/dashboard/")

@router.get("/maturity")
def ui_maturity_redirect(request: Request):
    from fastapi.responses import RedirectResponse
    return RedirectResponse("/ui/maturity/")

@router.get("/readiness")
def ui_readiness_redirect(request: Request):
    from fastapi.responses import RedirectResponse
    return RedirectResponse("/ui/readiness/")
