from app import db

class Destination(db.Model):
    __tablename__ = "destinations"
    id = db.Column(db.Integer, primary_key=True)
    nom_ville = db.Column(db.String(100), nullable=False)
    pays = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    favorites = db.relationship("UserFavorite", backref="destination", lazy=True)
