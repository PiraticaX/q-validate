from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime, timezone


class EvaluationMetadata(BaseModel):
    evaluation_id: str = Field(..., min_length=3)
    submitted_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class ProblemSchema(BaseModel):
    domain: str
    representation: str
    variable_count: int = Field(..., gt=0)
    constraint_count: int = Field(..., ge=0)
    stochastic: bool


class ClassicalBaselineSchema(BaseModel):
    best_known_methods: List[str]
    observed_runtime_seconds: float = Field(..., gt=0)
    scaling_behavior: str
    hardware_class: str


class BusinessConstraintsSchema(BaseModel):
    max_latency_seconds: float = Field(..., gt=0)
    error_tolerance: float = Field(..., ge=0, le=1)
    decision_frequency_per_day: int = Field(..., ge=1)
    annual_budget_usd: float = Field(..., ge=0)
    risk_tolerance: str


class DataProfileSchema(BaseModel):
    feature_count: int = Field(..., ge=0)
    sample_volume: int = Field(..., ge=0)
    update_frequency: str
    encoding_strategy: str


class QuantumResourcesSchema(BaseModel):
    estimated_logical_qubits: int = Field(..., gt=0)
    estimated_circuit_depth: int = Field(..., gt=0)
    algorithm_class: str
    entanglement_topology: str


class NoiseModelSchema(BaseModel):
    noise_sensitivity: str
    shots_required: int = Field(..., gt=0)
    error_mitigation_available: bool


class TimeHorizonSchema(BaseModel):
    required_by_year: int = Field(..., ge=2024)
    dependency_on_future_hardware: bool


class EconomicsSchema(BaseModel):
    estimated_quantum_cost_usd: float = Field(..., ge=0)
    classical_cost_usd: float = Field(..., ge=0)


class EvaluationInput(BaseModel):
    """
    Canonical Q-Validate evaluation intake schema.
    Validated before calling Physics Guardrail.
    """

    metadata: EvaluationMetadata
    problem: ProblemSchema
    classical_baseline: ClassicalBaselineSchema
    business_constraints: BusinessConstraintsSchema
    data_profile: DataProfileSchema
    quantum_resources: QuantumResourcesSchema
    noise_model: NoiseModelSchema
    time_horizon: TimeHorizonSchema
    economics: EconomicsSchema