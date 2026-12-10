"""
COSMOS Intent Detector

Determines the user's intent before any AI processing.
"""

from enum import Enum
import re


class Intent(str, Enum):
    POLICY = "policy"
    GENERAL = "general"
    GREETING = "greeting"
    JOKE = "joke"
    EXPLANATION = "explanation"
    INAPPROPRIATE = "inappropriate"
    UNKNOWN = "unknown"


GREETING_KEYWORDS = [
    "hi",
    "hello",
    "hey",
    "good morning",
    "good evening",
    "good afternoon",
]

JOKE_KEYWORDS = [
    "joke",
    "make me laugh",
    "funny",
]

POLICY_KEYWORDS = [
    "allow",
    "deny",
    "block",
    "permit",
    "ssh",
    "http",
    "https",
    "firewall",
    "ec2",
    "security group",
    "azure vm",
    "port",
]

EXPLANATION_KEYWORDS = [
    "what is",
    "explain",
    "how does",
    "difference between",
]

INAPPROPRIATE_KEYWORDS = [
    "hack",
    "malware",
    "virus",
    "ddos",
    "porn",
    "explicit",
]


def detect_intent(prompt: str) -> Intent:
    """
    Detect the user's intent.
    """

    prompt = prompt.lower().strip()

    for word in INAPPROPRIATE_KEYWORDS:
        if re.search(rf"\b{re.escape(word)}\b", prompt):
            return Intent.INAPPROPRIATE

    for word in GREETING_KEYWORDS:
        if word in prompt:
            return Intent.GREETING

    for word in JOKE_KEYWORDS:
        if word in prompt:
            return Intent.JOKE

    for word in POLICY_KEYWORDS:
        if word in prompt:
            return Intent.POLICY

    for word in EXPLANATION_KEYWORDS:
        if word in prompt:
            return Intent.EXPLANATION

    return Intent.GENERAL