from marshmallow import fields

from schemas.bases import BaseEmployeeSchema

class EmployeeResponseSchema(BaseEmployeeSchema):
    id = fields.String(dump_only=True)
    role = fields.String(dump_only=True)