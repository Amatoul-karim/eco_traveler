from marshmallow import Schema, fields, validate

class ActivitySchema(Schema):
    id = fields.Int(dump_only=True)
    nom = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    type = fields.Str(required=True, validate=validate.OneOf(["transport", "loisir", "repas"]))
    prix_estime = fields.Float()
