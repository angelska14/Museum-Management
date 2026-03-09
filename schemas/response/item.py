from marshmallow import Schema, fields


class ItemResponseSchema(Schema):
    id_item = fields.String()
    name = fields.String()
    description = fields.String(allow_none=True)
    location = fields.String()
    acceptance_year = fields.Integer()
    donor_information = fields.String()

    category_id = fields.String()
    employee_id = fields.String()

    created_on = fields.DateTime()
    updated_on = fields.DateTime()