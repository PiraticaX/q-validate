from fastapi import FastAPI
from backend.app.api.health import router as health_router
from backend.app.api.evaluations import router as evaluations_router

app = FastAPI(
    title="Q-Validate Backend",
    description="Quantum Readiness & Feasibility Intelligence Platform",
    version="0.1.0"
)

# Core routes
app.include_router(health_router, prefix="/health", tags=["Health"])
app.include_router(evaluations_router, prefix="/evaluations", tags=["Evaluations"])

