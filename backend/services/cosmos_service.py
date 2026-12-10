from sqlalchemy.orm import Session
from services.policy_dispatcher import dispatch_policy
from ai.brain import think
from services.ai_service import generate_policy, generate_general_response


def process_request(prompt: str, db: Session):
    """
    Main entry point for COSMOS.

    Every AI request passes through the Brain first.
    The Brain decides how the request should be handled.
    """

    thought = think(prompt)

    response_type = thought["response_type"]

    # Unsafe / inappropriate request
    if response_type == "reject":
        return {
            "status": "rejected",
            "message": "I can't assist with that request."
        }

    # Greeting
    if response_type == "greeting":
        return {
            "status": "success",
            "response": (
                "Hey! I'm COSMOS. 👋 "
                "What are we securing today?"
            )
        }

    # Joke
    if response_type == "joke":
        return {
            "status": "success",
            "response": (
                "Why did the firewall break up with the hacker? "
                "Too many boundary issues. 😄"
            )
        }

    # Policy request
    if response_type == "policy":
        policy = generate_policy(prompt, db)

        policy_data = {
            "policy_name": policy.policy_name,
            "resource": policy.resource,
            "action": policy.action,
            "source": policy.source,
            "port": policy.port
        }

        dispatch_result = dispatch_policy(policy_data)

        return {
            "status": "success",
            "response": "I've created and validated your security policy.",
            "policy": policy_data,
            "dispatch": dispatch_result
        }

    # General questions / explanations
    if response_type in ("general", "explanation"):

        answer = generate_general_response(prompt)

        return {
            "status": "success",
            "response": (
                f"{answer}\n\n"
                "Just a quick note: COSMOS is primarily designed for "
                "cloud-security operations. Questions unrelated to security "
                "use resources intended for its core purpose, so please keep "
                "future requests related to its security role."
            )
        }

    # Fallback
    return {
        "status": "error",
        "response": "I couldn't determine how to process that request."
    }