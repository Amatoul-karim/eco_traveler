from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from config import Config

db = SQLAlchemy()
ma = Marshmallow()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialisation des extensions avec l'application
    db.init_app(app)
    ma.init_app(app)

    # Importation et enregistrement des blueprints
    from blueprints.activites import activities_bp
    from blueprints.destinations import destinations_bp
    from blueprints.eco_plan import eco_plan_bp
    from blueprints.user_favorites import user_favorites_bp
    from blueprints.users import users_bp

    app.register_blueprint(activities_bp)
    app.register_blueprint(destinations_bp)
    app.register_blueprint(eco_plan_bp)
    app.register_blueprint(user_favorites_bp)
    app.register_blueprint(users_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()  # Crée les tables de la base de données
    app.run(debug=True)
