from flask import Flask
from .config import config_by_name
from .extensions import db, migrate


def create_app(config_name="development"):
    if config_name not in config_by_name:
        raise ValueError(
            f"Unknown config '{config_name}'. Choose from: {list(config_by_name)}"
        )

    config_class = config_by_name[config_name]
    config_class.validate()

    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config["APP_CONFIG_NAME"] = config_name

    print(f"[create_app] Active config: {config_name} -> {config_class.__name__}")
    app.logger.info("Using config %s", config_class.__name__)

    db.init_app(app)
    migrate.init_app(app, db)

    from .main import bp as main_bp
    app.register_blueprint(main_bp)

    return app