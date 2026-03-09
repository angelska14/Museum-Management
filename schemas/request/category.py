from marshmallow import Schema, fields, validate

class CategoryCreateSchema(Schema):
    name = fields.String(required=True, validate=validate.Length(min=2, max=50))
    description = fields.String(required=False, allow_none=True, validate=validate.Length(max=255))


class CategoryUpdateSchema(Schema):
    name = fields.String(required=False, validate=validate.Length(min=2, max=50))
    description = fields.String(required=False, allow_none=True, validate=validate.Length(max=255))