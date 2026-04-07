from flask import Blueprint

destinations_bp = Blueprint("destinations", __name__, url_prefix="/destinations")
activities_bp = Blueprint("activities", __name__, url_prefix="/activities")
eco_plan_bp = Blueprint("eco_plan", __name__, url_prefix="/eco_plan")
user_favorites_bp = Blueprint("user_favorites", __name__, url_prefix="/user_favorites")
users_bp = Blueprint("users", __name__, url_prefix="/users")
