from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
# PostgreSQL connection URL
DATABASE_URL = "postgresql://postgres:Ashish%402005@localhost:5432/cosmos_ai"

# Creates the connection to PostgreSQL
engine = create_engine(DATABASE_URL)

# Creates database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all SQLAlchemy models
Base = declarative_base()



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()