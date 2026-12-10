import requests
from sqlalchemy.orm import Session

from ai.constants import MODEL_NAME, OLLAMA_URL
from ai.prompts import SYSTEM_PROMPT
from ai.parser import parse_ai_response
from ai.validator import validate_policy

from schemas.policy import PolicyCreate
from services.policy_service import add_policy


def generate_policy(prompt: str, db: Session):
    """
    Generate a cloud security policy using Ollama,
    parse the response, validate it,
    save it to the database,
    and return the saved policy.
    """

    full_prompt = f"""
{SYSTEM_PROMPT}

User Request:
{prompt}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    raw_response = response.json()["response"]

    print("\n🤖 RAW COSMOS POLICY RESPONSE:")
    print(raw_response)
    print("=================================\n")

    policy_dict = parse_ai_response(raw_response)

    validated_policy = validate_policy(policy_dict)

    policy = PolicyCreate(**validated_policy)

    saved_policy = add_policy(db, policy)

    return saved_policy


def generate_general_response(prompt: str) -> str:
    """
    Generate a conversational response for general questions
    and explanations.
    """

    conversation_prompt = f"""
You are COSMOS, an AI-powered cloud security assistant.

Your personality:
- Professional and helpful
- Natural and conversational
- Around 20% humor
- Do not sound like a robotic assistant
- Keep answers clear and reasonably concise

The user said:

{prompt}

Respond naturally to the user.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": conversation_prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"].strip()