import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET")

    @classmethod
    def validate(cls):
        pass


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///dev.db")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET", "dev-only-jwt-secret")


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///:memory:")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET", "test-only-jwt-secret")


class ProductionConfig(Config):
    DEBUG = False

    @classmethod
    def validate(cls):
        missing = [
            name for name in ("DATABASE_URL", "JWT_SECRET") if not os.getenv(name)
        ]
        if missing:
            raise RuntimeError(
                f"Missing required environment variables for production: {', '.join(missing)}"
            )


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}