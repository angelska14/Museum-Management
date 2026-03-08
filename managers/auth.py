from datetime import timedelta, datetime

import jwt
from decouple import config
from flask_httpauth import HTTPTokenAuth

from models import EmployeeModel

auth = HTTPTokenAuth(scheme='Bearer')

class AuthManager:

    @staticmethod
    def encode_token(employee):
        try:
            payload = {
                'exp': datetime.utcnow() + timedelta(days=3),
                'sub': employee.id
            }
            return jwt.encode(
                payload,
                key=config('SECRET_KEY'),
                algorithm="HS256"
            )
        except Exception as e:
            raise e

    @staticmethod
    def decode_token(token):
        try:
            result = jwt.decode(
                jet=token,
                key=config('SECRET_KEY'),
                algorithms=["HS256"]
            )
            return result['sub']
        except jwt.exceptions.InvalidTokenError:
            raise Exception("Please login again!")


@auth.verify_token
def verify_token(token):
    try:
        user_id = EmployeeModel.decode_token(token)
        return EmployeeModel.query.filter_by(id=user_id).first()
    except Exception:
        return None