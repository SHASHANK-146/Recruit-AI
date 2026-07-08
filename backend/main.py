from fastapi import FastAPI
from app.routes import jobs, candidates, ats, dashboard, tests

app = FastAPI(
    title="Recruit AI",
    version="1.0.0",
    description="AI Powered Resume Screening Platform"
)

app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(candidates.router, prefix="/candidates", tags=["Candidates"])
app.include_router(ats.router, prefix="/ats", tags=["ATS"])
app.include_router(tests.router, prefix="/tests", tags=["Tests"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])

@app.get("/")
def home():
    return {
        "project": "Recruit AI",
        "status": "Running"
    }