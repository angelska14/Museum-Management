from werkzeug.security import generate_password_hash, check_password_hash

from db import db
from models import EmployeeModel

class EmployeeManager:
    @staticmethod
    def register(user_data):
        if EmployeeModel.query.filter_by(email=user_data['email']).first():
            raise ValueError("Email already registered")

        user_data['password'] = generate_password_hash(
            user_data['password'],
            method='pbkdf2:sha256'
        )

        user = EmployeeModel(**user_data)
        db.session.add(user)
        db.session.flush()

        return user

    @staticmethod
    def login(user_data):
        user = EmployeeModel.query.filter_by(email=user_data['email']).first()

        if not user or not check_password_hash(user.password, user_data['password']):
            raise ValueError("Invalid credentials")

        return user

    @staticmethod
    def get_user_by_id(user_id):
        return EmployeeModel.query.filter_by(id=user_id).first()