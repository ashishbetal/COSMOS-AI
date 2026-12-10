from pydantic import BaseModel

class AIRequest(BaseModel):
    prompt: str


class AIResponse(BaseModel):
    policy_name: str
    resource: str
    action: str
    source: str
    port: int