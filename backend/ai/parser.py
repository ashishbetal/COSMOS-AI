import json
import re


def parse_ai_response(response: str) -> dict:
    """
    Extracts a JSON object from Ollama's response
    and converts it into a Python dictionary.
    """

    response = response.strip()

    # First try: response is already pure JSON
    try:
        return json.loads(response)

    except json.JSONDecodeError:
        pass

    # Second try: extract the first JSON object from the response
    match = re.search(r"\{.*\}", response, re.DOTALL)

    if not match:
        raise ValueError("Invalid JSON returned by AI.")

    json_text = match.group(0)

    try:
        return json.loads(json_text)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON returned by AI.")