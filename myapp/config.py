import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    MONGODB_HOST = os.environ.get("MONGODB_URI", "mongodb://localhost:27017/myapp")
    WTF_CSRF_TIME_LIMIT = None


def get_config():
    env = os.environ.get("FLASK_ENV", "development")
    return Config()


