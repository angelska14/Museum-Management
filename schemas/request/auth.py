from marshmallow import fields, validate, Schema

from models import EmployeeRoleEnum
from schemas.bases import PasswordValidationMixin, BaseEmployeeSchema

class EmployeeRegistrySchema(BaseEmployeeSchema, PasswordValidationMixin):
    password_error = 'Password must contain uppercase, number and special symbol!'
    role = fields.String(validate=validate.OneOf(
        [role.value for role in EmployeeRoleEnum]
    ))


class EmployeeSignInSchema(BaseEmployeeSchema, PasswordValidationMixin):
    password_error = 'Not a valid password!'