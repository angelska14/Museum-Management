from marshmallow import Schema, fields, validate, validates, ValidationError
from password_strength import PasswordPolicy

policy = PasswordPolicy.from_names(
    uppercase=1,
    special=1,
    length=8,
)

class BaseEmployeeSchema(Schema):
    email = fields.Email(required=True)
    user_name = fields.String(required=True, validate=validate.Length(min=2, max=10))

class PasswordValidationMixin:
    password = fields.String(required=True)
    password_error = 'Invalid password!'

    @validates('password')
    def validate_password(self, value):
        errors = policy.test(value)
        if errors:
            raise ValidationError(self.password_error)