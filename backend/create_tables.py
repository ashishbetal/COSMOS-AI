from database import Base, engine

# Register all models
import models.user
import models.policy
import models.audit_log

Base.metadata.create_all(bind=engine)

print("✅ All tables created successfully!")