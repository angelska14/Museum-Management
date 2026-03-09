import uuid

from sqlalchemy import func

from db import db

class CategoryModel(db.Model):
    __tablename__ = 'categories'

    category_id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(15), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    created_on = db.Column(db.DateTime, server_default=func.now())
    updated_on = db.Column(db.DateTime, onupdate=func.now(), server_default=func.now())