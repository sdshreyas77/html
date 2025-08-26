from flask import Flask


def create_app() -> Flask:
	app = Flask(__name__)

	# Register blueprints
	from routes.user import user_bp
	app.register_blueprint(user_bp, url_prefix="/user")

	@app.get("/")
	def root():
		return {"status": "ok"}

	return app


if __name__ == "__main__":
	app = create_app()
	app.run(host="0.0.0.0", port=5000, debug=True)
