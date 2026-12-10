from sqlalchemy import Column, Integer, String

from database import Base


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, index=True)
    policy_name = Column(String, nullable=False)
    resource = Column(String, nullable=False)
    action = Column(String, nullable=False)
    source = Column(String, nullable=False)
    port = Column(Integer, nullable=False)