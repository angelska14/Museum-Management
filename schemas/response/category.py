from marshmallow import Schema, fields


class CategoryResponseSchema(Schema):
    id = fields.String()
    name = fields.String()
    description = fields.String(allow_none=True)
    created_on = fields.DateTime()
    updated_on = fields.DateTime()