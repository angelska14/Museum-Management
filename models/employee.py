import uuid

from sqlalchemy import func

from db import db
from models.enums import EmployeeRoleEnum

class EmployeeModel(db.Model):
    __tablename__ = 'employees'

    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(10), nullable=False)
    password = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    role = db.Column(db.Enum(EmployeeRoleEnum), default=EmployeeRoleEnum.GUIDE)
    created_on = db.Column(db.DateTime, server_default=func.now())
    updated_on = db.Column(db.DateTime, onupdate=func.now(), server_default=func.now())