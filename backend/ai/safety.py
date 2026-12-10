"""
COSMOS Safety Engine

Performs lightweight safety checks before
sending requests to the AI model.
"""

from dataclasses import dataclass


@dataclass
class SafetyResult:
    safe: bool
    reason: str = ""


BLOCKED_KEYWORDS = [
    "create malware",
    "write ransomware",
    "ddos",
    "steal password",
    "steal credentials",
    "phishing",
    "keylogger",
    "virus",
    "trojan",
]


def check_safety(prompt: str) -> SafetyResult:
    """
    Returns whether the prompt is safe.
    """

    prompt = prompt.lower()

    for keyword in BLOCKED_KEYWORDS:
        if keyword in prompt:
            return SafetyResult(
                safe=False,
                reason=f"Blocked keyword detected: {keyword}"
            )

    return SafetyResult(safe=True)