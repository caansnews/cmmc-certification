from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Import ONLY routers — never import models here
from app.routers import (
    readiness,
    maturity,
    dashboard,
    changes,
    controls,
    evidence,
    evidence_items,
    exceptions,
    issues,
    policies,
    reports,
    reviews,
    risks,
    ssp_poam,
    training,
    vendors,
    ui,
)

from app.db import engine
from app.models import Base
from app.workflows.supervisor import build_supervisor

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CMMC GRC Portal")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

def include_all_routers(app):
    app.include_router(changes.router)
    app.include_router(controls.router)
    app.include_router(evidence.router)
    app.include_router(evidence_items.router)
    app.include_router(exceptions.router)
    app.include_router(issues.router)
    app.include_router(policies.router)
    app.include_router(reports.router)
    app.include_router(reviews.router)
    app.include_router(risks.router)
    app.include_router(ssp_poam.router)
    app.include_router(training.router)
    app.include_router(vendors.router)
    app.include_router(ui.router)
    app.include_router(readiness.router)
    app.include_router(maturity.router)
    app.include_router(dashboard.router)

include_all_routers(app)

supervisor = build_supervisor()

@app.get("/")
def root():
    from fastapi.responses import RedirectResponse
    return RedirectResponse("/ui/")