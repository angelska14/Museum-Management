import uuid

from sqlalchemy import func, ForeignKey

from db import db


class ItemModel(db.Model):
    __tablename__ = 'items'

    id_item = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    acceptance_year = db.Column(db.Integer, nullable=False)
    donor_information = db.Column(db.String(50))

    category_id = db.Column(db.String(), ForeignKey('categories.category_id'), nullable=False)
    category = db.relationship("CategoryModel")

    employee_id = db.Column(db.String(), ForeignKey('employees.id'), nullable=False)
    employee = db.relationship("EmployeeModel")

    created_on = db.Column(db.DateTime, server_default=func.now())
    updated_on = db.Column(db.DateTime, onupdate=func.now(), server_default=func.now())