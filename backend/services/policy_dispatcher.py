"""
COSMOS Policy Dispatcher

Prepares validated common-language security policies
for the cloud and security infrastructure teams.

Actual network communication will be added later.
"""


def dispatch_policy(policy: dict):
    """
    Prepare the policy for User 27 and User 63.

    User 27:
        AWS / Azure / pfSense / cloud infrastructure

    User 63:
        NGINX / ModSecurity / Suricata / Wazuh
    """

    common_policy = {
        "policy_name": policy["policy_name"],
        "resource": policy["resource"],
        "action": policy["action"],
        "source": policy["source"],
        "port": policy["port"]
    }

    return {
        "user_27": {
            "target": "cloud",
            "status": "pending",
            "payload": common_policy
        },
        "user_63": {
            "target": "security",
            "status": "pending",
            "payload": common_policy
        }
    }