from marshmallow import Schema, fields

class ItemSchema(Schema):
    firstName = fields.Str(required=True)
    surName = fields.Str(required=True)
    price = fields.Int(required=True)