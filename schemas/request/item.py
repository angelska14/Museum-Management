from marshmallow import Schema, fields, validate

class ItemCreateSchema(Schema):
    name = fields.String(required=True, validate=validate.Length(min=2, max=50))
    description = fields.String(required=False, allow_none=True, validate=validate.Length(max=255))
    location = fields.String(required=True, validate=validate.Length(min=2, max=100))
    acceptance_year = fields.String(required=True)
    donor_information = fields.String(required=False)

    category_id = fields.String(required=True)
    employee_id = fields.String(required=True)



class ItemUpdateSchema(Schema):
    name = fields.String(required=False, validate=validate.Length(min=2, max=50))
    description = fields.String(required=False, allow_none=True, validate=validate.Length(max=255))
    location = fields.String(validate=validate.Length(min=2, max=100))
    acceptance_year = fields.Integer()
    donor_information = fields.String(allow_none=True)

    category_id = fields.String()