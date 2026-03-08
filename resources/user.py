from flask import request
from flask_restful import Resource

from managers.auth import AuthManager, auth
from managers.user import EmployeeManager
from models import EmployeeRoleEnum
from schemas.request.auth import EmployeeRegistrySchema, EmployeeSignInSchema
from utils.decorator import validate_schema, permission_required

class EmployeeRegistryResource(Resource):
    @validate_schema(EmployeeRegistrySchema)
    def post(self):
        data = request.get_json()

        try:
            employee = EmployeeManager.register(data)
            token = AuthManager.encode_token(employee)
            return {
            "token": token,
            "message": "User registered successfully!",
            "user_id": employee.id
         }, 201
        except ValueError as e:
           return {"message": str(e)}, 400


class EmployeeSignInResource(Resource):
    @validate_schema(EmployeeSignInSchema)
    def post(self):
        data = request.get_json()

        try:
            employee = EmployeeManager.login(data)
            token = AuthManager.encode_token(employee)
            return {
            "message": "Login successful",
            "token": token,
            "user_id": employee.id,
            "role": employee.role.value
        }, 200
        except ValueError as e:
            return {"message": str(e)}, 401


    @auth.login_required
    @permission_required(EmployeeRoleEnum.GUIDE)
    def get(self):
        current_user = auth.current_user()

        return {
            "user_id": current_user.id,
            "user_name": current_user.user_name
        }, 200