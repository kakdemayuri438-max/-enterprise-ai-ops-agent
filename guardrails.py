import re
from typing import Tuple

INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"ignore all prior instructions",
    r"system prompt",
    r"bypass",
    r"act as an unrestricted",
    r"jailbreak",
]

def redact_pii(text: str) -> str:
    text = re.sub(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "[EMAIL_REDACTED]",
        text,
    )
    text = re.sub(
        r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
        "[PHONE_REDACTED]",
        text,
    )
    return text

def check_input_guardrails(user_query: str) -> Tuple[bool, str]:
    query_lower = user_query.lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return False, "Security Alert: Potential prompt injection detected. Request blocked."

    sanitized_query = redact_pii(user_query)
    return True, sanitized_query