from flask import request
from flask_restful import Resource

from managers.category import CategoryManager
from schemas.request.category import CategoryCreateSchema, CategoryUpdateSchema
from schemas.response.category import CategoryResponseSchema
from utils.decorator import validate_schema

class CategoryResource(Resource):
    def get(self, category_id):
        category = CategoryManager.get_category_by_id(category_id)
        if not category:
            return {"message": "Category not found."}, 404

        return CategoryResponseSchema().dump(category), 200

    @validate_schema(CategoryUpdateSchema)
    def put(self, category_id):
        category = CategoryManager.get_category_by_id(category_id)

        if not category:
            return {"message": "Category not found."}, 404

        data = request.get_json()
        updated_category = CategoryManager.update(data, category)

        return CategoryResponseSchema().dump(updated_category), 200

    def delete(self, item_id):
        item = CategoryManager.get_category_by_id(item_id)

        if not item:
            return {"message": "Category not found."}, 404

        CategoryManager.delete(item)

        return {"message": "Category deleted successfully."}, 200
