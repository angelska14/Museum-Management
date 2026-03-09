from db import db

from models.category import CategoryModel

class CategoryManager:
    @staticmethod
    def get_all():
        return CategoryModel.query.all()

    @staticmethod
    def get_category_by_id(category_id):
        return CategoryModel.query.filter_by(id=category_id).first()

    @staticmethod
    def create(data):
        category = CategoryModel(**data)
        db.session.add(category)
        db.session.commit()
        return category

    @staticmethod
    def update(category, data):
        if "name" in data:
            category.name = data["name"]
        if "description" in data:
            category.description = data["description"]

        db.session.commit()
        return category

    @staticmethod
    def delete(category):
        db.session.delete(category)
        db.session.commit()

