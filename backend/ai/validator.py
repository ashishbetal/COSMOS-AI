import ipaddress

from ai.constants import SUPPORTED_ACTIONS, SUPPORTED_RESOURCES


def validate_policy(policy: dict) -> dict:
    """
    Validates the AI-generated cloud security policy.
    Returns the validated policy if successful.
    Raises ValueError if validation fails.
    """

    required_fields = [
        "policy_name",
        "resource",
        "action",
        "source",
        "port",
    ]

    # Check required fields
    for field in required_fields:
        if field not in policy:
            raise ValueError(f"Missing required field: {field}")

    # Validate resource
    if policy["resource"] not in SUPPORTED_RESOURCES:
        raise ValueError(
            f"Unsupported resource: {policy['resource']}"
        )

    # Validate action
    if policy["action"].lower() not in SUPPORTED_ACTIONS:
        raise ValueError(
            f"Unsupported action: {policy['action']}"
        )

    # Validate port
    port = policy["port"]

    if not isinstance(port, int):
        raise ValueError("Port must be an integer.")

    if port < 1 or port > 65535:
        raise ValueError("Port must be between 1 and 65535.")

    # Validate source
    source = policy["source"]

    if source.lower() != "any":
        try:
            ipaddress.ip_address(source)
        except ValueError:
            raise ValueError("Invalid source IP address.")

    return policy