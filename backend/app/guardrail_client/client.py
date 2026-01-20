import requests
from typing import Dict, Any, Optional
from dataclasses import dataclass

from backend.app.guardrail_client.exceptions import (
    GuardrailClientError,
    GuardrailUnavailableError,
    GuardrailTimeoutError,
    GuardrailResponseError
)
from backend.app.guardrail_client.schemas import GuardrailRequest, GuardrailResponse


@dataclass(frozen=True)
class GuardrailClientConfig:
    base_url: str
    timeout_seconds: float = 10.0


class PhysicsGuardrailClient:
    """
    Authoritative client for the Physics Guardrail service.
    Treats the guardrail as immutable decision authority.
    """

    def __init__(self, config: GuardrailClientConfig):
        self._base_url = config.base_url.rstrip("/")
        self._timeout = config.timeout_seconds

    def evaluate(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send an evaluation request to the Physics Guardrail.

        - Never mutates payload
        - Never infers verdicts
        - Returns guardrail response verbatim (validated)
        """

        # Validate outbound payload shape (fail fast)
        GuardrailRequest.model_validate(payload)

        url = f"{self._base_url}/evaluate"

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=self._timeout
            )

        except requests.Timeout as exc:
            raise GuardrailTimeoutError(
                f"Physics Guardrail timeout after {self._timeout}s"
            ) from exc

        except requests.RequestException as exc:
            raise GuardrailUnavailableError(
                "Physics Guardrail unreachable"
            ) from exc

        if response.status_code != 200:
            raise GuardrailResponseError(
                f"Guardrail error {response.status_code}: {response.text}"
            )

        try:
            data = response.json()
        except ValueError as exc:
            raise GuardrailResponseError(
                "Guardrail returned non-JSON response"
            ) from exc

        # Validate inbound response shape (authoritative)
        validated = GuardrailResponse.model_validate(data)
        return validated.model_dump()
    
    