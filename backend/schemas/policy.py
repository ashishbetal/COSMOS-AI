from pydantic import BaseModel


class PolicyCreate(BaseModel):
    policy_name: str
    resource: str
    action: str
    source: str
    port: int


class PolicyUpdate(BaseModel):
    policy_name: str | None = None
    resource: str | None = None
    action: str | None = None
    source: str | None = None
    port: int | None = None


class PolicyResponse(PolicyCreate):
    id: int

    class Config:
        from_attributes = True