from marshmallow import Schema, fields

class UserFavoriteSchema(Schema):
    id = fields.Int(dump_only=True)
    user_id = fields.Int(required=True)
    destination_id = fields.Int(required=True)
