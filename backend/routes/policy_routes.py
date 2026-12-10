from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import Depends

from auth.auth_dependency import get_current_user
from database import get_db
from schemas.policy import PolicyCreate, PolicyUpdate
from services.policy_service import (
    add_policy,
    fetch_all_policies,
    fetch_policy,
    remove_policy,
    update_existing_policy,
)

router = APIRouter(tags=["Policy"])


@router.post("/policy")
def create_new_policy(policy: PolicyCreate, db: Session = Depends(get_db)):
    new_policy = add_policy(db, policy)

    return {
        "status": "success",
        "id": new_policy.id
    }


@router.get("/policies")
def get_policies(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return fetch_all_policies(db)


@router.get("/policy/{policy_id}")
def get_policy(policy_id: int, db: Session = Depends(get_db)):
    policy = fetch_policy(db, policy_id)

    if policy is None:
        raise HTTPException(status_code=404, detail="Policy not found")

    return policy

@router.put("/policy/{policy_id}")
def update_policy_route(
    policy_id: int,
    updated_policy: PolicyUpdate,
    db: Session = Depends(get_db)
):
    policy = fetch_policy(db, policy_id)

    if policy is None:
        raise HTTPException(status_code=404, detail="Policy not found")

    updated = update_existing_policy(db, policy, updated_policy)

    return {
        "status": "success",
        "policy": updated
    }

@router.delete("/policy/{policy_id}")
def delete_existing_policy(policy_id: int, db: Session = Depends(get_db)):
    policy = fetch_policy(db, policy_id)

    if policy is None:
        raise HTTPException(status_code=404, detail="Policy not found")

    remove_policy(db, policy)

    return {
        "status": "success",
        "message": f"Policy {policy_id} deleted successfully"
    }