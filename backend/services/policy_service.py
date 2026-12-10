from repositories.policy_repository import (
    create_policy,
    get_all_policies,
    get_policy_by_id,
    delete_policy
)

from repositories.policy_repository import update_policy

def update_existing_policy(db, policy, updated_data):
    return update_policy(db, policy, updated_data)

def add_policy(db, policy):
    return create_policy(db, policy)


def fetch_all_policies(db):
    return get_all_policies(db)


def fetch_policy(db, policy_id):
    return get_policy_by_id(db, policy_id)


def remove_policy(db, policy):
    delete_policy(db, policy)