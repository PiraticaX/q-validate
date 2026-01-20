from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from backend.app.schemas.evaluation_input import EvaluationInput
from backend.app.guardrail_client.client import (
    PhysicsGuardrailClient,
    GuardrailClientConfig
)
from backend.app.guardrail_client.exceptions import (
    GuardrailUnavailableError,
    GuardrailTimeoutError,
    GuardrailResponseError
)

router = APIRouter()

guardrail_client = PhysicsGuardrailClient(
    GuardrailClientConfig(
        base_url="http://localhost:8000",
        timeout_seconds=10.0
    )
)


@router.post("/run")
def run_evaluation(input_data: EvaluationInput) -> Dict[str, Any]:
    """
    Validate input → delegate feasibility to Physics Guardrail → return verdict.
    """

    try:
        # Forward validated payload as-is
        payload = input_data.model_dump()
        result = guardrail_client.evaluate(payload)
        return result

    except GuardrailTimeoutError as exc:
        raise HTTPException(status_code=504, detail=str(exc))

    except GuardrailUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    except GuardrailResponseError as exc:
        raise HTTPException(status_code=502, detail=str(exc))

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected evaluation error: {exc}"
        )