from typing import List, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime


# -----------------------------
# Guardrail Verdict Enum
# -----------------------------

class GuardrailVerdict(str, Enum):
    NO_GO = "NO_GO"
    RESEARCH_ONLY = "RESEARCH_ONLY"
    HYBRID_ASSIST = "HYBRID_ASSIST"
    STRATEGIC_SHIFT = "STRATEGIC_SHIFT"


# -----------------------------
# Constraint Output Schema
# -----------------------------

class ConstraintResult(BaseModel):
    name: str
    status: str = Field(..., description="PASS | WARN | FAIL")
    blocking: bool
    message: str


# -----------------------------
# Summary Schema
# -----------------------------

class EvaluationSummary(BaseModel):
    total_constraints: int
    failures: int
    warnings: int
    passes: int


# -----------------------------
# Guardrail Response Schema
# -----------------------------

class GuardrailResponse(BaseModel):
    evaluation_id: str
    rule_version: str
    verdict: GuardrailVerdict
    generated_at: datetime
    constraints: List[ConstraintResult]
    summary: EvaluationSummary
    metadata: Dict[str, Any] = Field(default_factory=dict)


# -----------------------------
# Guardrail Request Schema
# -----------------------------

class GuardrailRequest(BaseModel):
    """
    Thin validation wrapper.
    Exact structure mirrors Physics Guardrail input schema.
    """
    metadata: Dict[str, Any]
    problem: Dict[str, Any]
    classical_baseline: Dict[str, Any]
    business_constraints: Dict[str, Any]
    data_profile: Dict[str, Any]
    quantum_resources: Dict[str, Any]
    noise_model: Dict[str, Any]
    time_horizon: Dict[str, Any]
    economics: Dict[str, Any]

    