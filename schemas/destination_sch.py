from marshmallow import Schema, fields, validate

class DestinationSchema(Schema):
    id = fields.Int(dump_only=True)
    nom_ville = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    pays = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    description = fields.Str()
