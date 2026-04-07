from flask import Blueprint, request, jsonify
from services.gemin_service import get_eco_plan
from models.destination import Destination

eco_plan_bp = Blueprint("eco_plan", __name__, url_prefix="/destinations")

@eco_plan_bp.route("/<int:destination_id>/eco-plan", methods=["POST"])
def generate_eco_plan(destination_id):
    # Récupère la destination
    destination = Destination.query.get_or_404(destination_id)

    # Récupère la liste des activités envoyées dans le corps de la requête
    activities = request.json.get("activities", [])

    # Appelle le service Gemini (simulé)
    eco_plan = get_eco_plan(destination.description, activities)

    # Retourne la réponse
    return jsonify(eco_plan), 200
