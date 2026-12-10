from enum import Enum


class Role(str, Enum):
    ADMIN = "admin"
    SECURITY_ENGINEER = "security_engineer"
    SECURITY_ANALYST = "security_analyst"
    VIEWER = "viewer"