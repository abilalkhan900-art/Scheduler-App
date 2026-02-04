import os

class Settings:
    PROJECT_NAME = "Scheduler App"
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    ACCESS_TOKEN_EXPIRE_MINUTES = 60

settings = Settings()
