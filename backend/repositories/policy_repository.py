from sqlalchemy.orm import Session
from models.policy import Policy


def create_policy(db: Session, policy_data):
    policy = Policy(
        policy_name=policy_data.policy_name,
        resource=policy_data.resource,
        action=policy_data.action,
        source=policy_data.source,
        port=policy_data.port
    )

    db.add(policy)
    db.commit()
    db.refresh(policy)

    return policy


def get_all_policies(db: Session):
    return db.query(Policy).all()


def get_policy_by_id(db: Session, policy_id: int):
    return db.query(Policy).filter(Policy.id == policy_id).first()


def update_policy(db: Session, policy, updated_data):
    update_data = updated_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(policy, key, value)

    db.commit()
    db.refresh(policy)

    return policy


def delete_policy(db: Session, policy):
    db.delete(policy)
    db.commit()