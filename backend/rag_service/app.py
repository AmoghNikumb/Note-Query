from flask import Flask
from config import Config
from db import db_manager
from routes.ask import ask_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize database pool
    db_manager.initialize_pool()

    # Register blueprints
    app.register_blueprint(ask_bp)

    @app.route("/health", methods=["GET"])
    def health_check():
        return {"status": "healthy"}, 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=Config.PORT)
