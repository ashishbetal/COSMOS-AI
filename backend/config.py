import os

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Settings:
    # JWT Configuration
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    )


# Create a single settings object
settings = Settings()