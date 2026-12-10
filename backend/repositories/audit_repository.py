from models.audit_log import AuditLog


def create_log(db, username, action, status):
    log = AuditLog(
        username=username,
        action=action,
        status=status
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return log