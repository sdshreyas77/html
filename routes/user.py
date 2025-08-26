from flask import Blueprint


user_bp = Blueprint("user", __name__)


@user_bp.get("/ping")
def ping():
	return {"message": "pong"}
