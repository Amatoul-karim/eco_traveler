from flask import Blueprint, request, jsonify
from schemas.user_sch import UserSchema
from models.user import User
from app import db

users_bp = Blueprint("users", __name__, url_prefix="/users")

# Créer un utilisateur
@users_bp.route("/", methods=["POST"])
def create_user():
    schema = UserSchema()
    try:
        data = schema.load(request.json)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    user = User(**data)
    db.session.add(user)
    db.session.commit()
    return schema.dump(user), 201

# Lire tous les utilisateurs
@users_bp.route("/", methods=["GET"])
def get_users():
    users = User.query.all()
    schema = UserSchema(many=True)
    return jsonify(schema.dump(users))

# Lire un utilisateur par ID
@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    schema = UserSchema()
    return jsonify(schema.dump(user))

# Modifier un utilisateur
@users_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    schema = UserSchema(partial=True)  # partial=True permet de mettre à jour seulement certains champs
    try:
        data = schema.load(request.json)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    for key, value in data.items():
        setattr(user, key, value)

    db.session.commit()
    return schema.dump(user)

# Supprimer un utilisateur
@users_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "Utilisateur supprimé avec succès"}), 200
