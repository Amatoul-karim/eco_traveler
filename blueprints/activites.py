from flask import Blueprint, request, jsonify
from schemas.activite_sch import ActivitySchema
from models.activite import Activite
from app import db

activities_bp = Blueprint("activities", __name__, url_prefix="/activites")

@activities_bp.route("/", methods=["POST"])
def create_activity():
    schema = ActivitySchema()
    data = schema.load(request.json)
    activite = Activite(**data)
    db.session.add(activite)
    db.session.commit()
    return schema.dump(activite), 201

@activities_bp.route("/", methods=["GET"])
def get_activities():
    activities = Activite.query.all()
    schema = ActivitySchema(many=True)
    return schema.dump(activities), 200

@activities_bp.route("/<int:id>", methods=["GET"])
def get_activity(id):
    activite = Activite.query.get_or_404(id)
    schema = ActivitySchema()
    return schema.dump(activite), 200

@activities_bp.route("/<int:id>", methods=["PUT"])
def update_activity(id):
    activite = Activite.query.get_or_404(id)
    schema = ActivitySchema()
    data = schema.load(request.json)
    for key, value in data.items():
        setattr(activite, key, value)
    db.session.commit()
    return schema.dump(activite), 200

@activities_bp.route("/<int:id>", methods=["DELETE"])
def delete_activity(id):
    activite = Activite.query.get_or_404(id)
    db.session.delete(activite)
    db.session.commit()
    return "", 204
