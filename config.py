import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-this-secret-key")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///roadwatch.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEVICE_API_KEY = os.getenv("DEVICE_API_KEY", "dev-device-key-change-me")
    ADMIN_NAME = os.getenv("ADMIN_NAME", "RoadWatch Administrator")
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@roadwatch.local")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "RoadWatch!2026")
