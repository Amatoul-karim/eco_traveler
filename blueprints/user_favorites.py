from flask import Blueprint, request, jsonify
from schemas.user_favorite_sch import UserFavoriteSchema
from models.user_favorite import UserFavorite
from models.user import User
from models.destination import Destination
from app import db

user_favorites_bp = Blueprint("user_favorites", __name__, url_prefix="/user_favorites")

@user_favorites_bp.route("/<int:user_id>/favorites", methods=["POST"])
def add_favorite(user_id):
    schema = UserFavoriteSchema()
    data = schema.load(request.json)
    user = User.query.get_or_404(user_id)
    destination = Destination.query.get_or_404(data["destination_id"])
    favorite = UserFavorite(user_id=user_id, destination_id=destination.id)
    db.session.add(favorite)
    db.session.commit()
    return schema.dump(favorite), 201

@user_favorites_bp.route("/<int:user_id>/favorites/<int:favorite_id>", methods=["DELETE"])
def remove_favorite(user_id, favorite_id):
    favorite = UserFavorite.query.filter_by(id=favorite_id, user_id=user_id).first_or_404()
    db.session.delete(favorite)
    db.session.commit()
    return "", 204

@user_favorites_bp.route('/', methods=['GET'])
def get_user_favorites():
    user_favorites = UserFavorite.query.all()
    # Logique pour retourner les favoris des utilisateurs
    return jsonify([{'id': fav.id, 'user_id': fav.user_id, 'destination_id': fav.destination_id} for fav in user_favorites])