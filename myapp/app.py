from flask import Flask
from flask_wtf import CSRFProtect
from mongoengine import connect

from config import get_config


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(get_config())

    connect(host=app.config["MONGODB_HOST"])  # MongoEngine init
    CSRFProtect(app)

    from routes.users import users_bp

    app.register_blueprint(users_bp, url_prefix="/users")

    @app.get("/")
    def root():
        return "OK"

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)


