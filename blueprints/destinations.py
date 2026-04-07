from flask import Blueprint, request, jsonify, current_app
from schemas.destination_sch import DestinationSchema
from models.destination import Destination
from app import db

destinations_bp = Blueprint("destinations", __name__, url_prefix="/destinations")

@destinations_bp.route("/", methods=["POST"])
def create_destination():
    schema = DestinationSchema()
    data = schema.load(request.json)
    destination = Destination(**data)
    db.session.add(destination)
    db.session.commit()
    return schema.dump(destination), 201

@destinations_bp.route("/", methods=["GET"])
def get_destinations():
    country = request.args.get("country")
    query = Destination.query
    if country:
        query = query.filter_by(pays=country)
    destinations = query.all()
    schema = DestinationSchema(many=True)
    return schema.dump(destinations), 200

@destinations_bp.route("/<int:id>", methods=["GET"])
def get_destination(id):
    destination = Destination.query.get_or_404(id)
    schema = DestinationSchema()
    return schema.dump(destination), 200

@destinations_bp.route("/<int:id>", methods=["PUT"])
def update_destination(id):
    destination = Destination.query.get_or_404(id)
    schema = DestinationSchema()
    data = schema.load(request.json)
    for key, value in data.items():
        setattr(destination, key, value)
    db.session.commit()
    return schema.dump(destination), 200

@destinations_bp.route("/<int:id>", methods=["DELETE"])
def delete_destination(id):
    destination = Destination.query.get_or_404(id)
    db.session.delete(destination)
    db.session.commit()
    return "", 204
