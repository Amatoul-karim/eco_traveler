from marshmallow import Schema, fields, validate

class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    nom = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    prenom = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    email = fields.Email(required=True)
    adresse = fields.Str(required=False)
