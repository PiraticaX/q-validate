class GuardrailClientError(Exception):
    """Base exception for all Physics Guardrail client errors."""
    pass


class GuardrailUnavailableError(GuardrailClientError):
    """
    Raised when the Physics Guardrail service is unreachable
    (network error, DNS issue, service down).
    """
    pass


class GuardrailTimeoutError(GuardrailClientError):
    """
    Raised when the Physics Guardrail does not respond
    within the configured timeout.
    """
    pass


class GuardrailResponseError(GuardrailClientError):
    """
    Raised when the Physics Guardrail returns an invalid
    or non-success response.
    """
    pass

