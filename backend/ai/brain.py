"""
COSMOS Brain

This is the central decision-making module.

Every request enters here before
any AI model is called.
"""

from ai.intent_detector import detect_intent, Intent
from ai.safety import check_safety


DEBUG_MODE = True


def think(prompt: str):
    """
    Analyze the user's prompt and decide
    what should happen next.
    """

    # Detect the user's intent
    intent = detect_intent(prompt)

    # Run safety checks
    safety = check_safety(prompt)

    thought = {
        "intent": intent,
        "safe": safety.safe,
        "safety_reason": safety.reason,
        "call_llm": False,
        "save_policy": False,
        "ask_followup": False,
        "response_type": None,
    }

    # Reject unsafe requests immediately
    if not safety.safe:
        thought["response_type"] = "reject"

    # Otherwise continue normally
    elif intent == Intent.GREETING:
        thought["response_type"] = "greeting"

    elif intent == Intent.JOKE:
        thought["response_type"] = "joke"

    elif intent == Intent.EXPLANATION:
        thought["call_llm"] = True
        thought["response_type"] = "explanation"

    elif intent == Intent.GENERAL:
        thought["call_llm"] = True
        thought["response_type"] = "general"

    elif intent == Intent.INAPPROPRIATE:
        thought["response_type"] = "reject"

    elif intent == Intent.POLICY:
        thought["call_llm"] = True
        thought["save_policy"] = True
        thought["response_type"] = "policy"

    else:
        thought["response_type"] = "unknown"

    # Debug output
    if DEBUG_MODE:

        print("\n🧠 ===============================")
        print("         COSMOS BRAIN")
        print("=================================")
        print(f"Intent         : {thought['intent']}")
        print(f"Safe           : {thought['safe']}")
        print(f"Call LLM       : {thought['call_llm']}")
        print(f"Save Policy    : {thought['save_policy']}")
        print(f"Follow-up      : {thought['ask_followup']}")
        print(f"Response Type  : {thought['response_type']}")

        if not thought["safe"]:
            print(f"Safety Reason  : {thought['safety_reason']}")

        print("=================================\n")

    return thought