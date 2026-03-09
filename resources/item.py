from flask import request
from flask_restful import Resource

from managers.item import ItemManager
from schemas.request.item import ItemCreateSchema, ItemUpdateSchema
from schemas.response.item import ItemResponseSchema
from utils.decorator import validate_schema, permission_required

class ItemResource(Resource):
    def get(self, item_id):
        item = ItemManager.get_item_by_id(item_id)

        if not item:
            return {"message": "Item not found."}, 404

        return ItemResponseSchema().dump(item), 200

    @validate_schema(ItemUpdateSchema)
    def put(self, item_id):
        item = ItemManager.get_item_by_id(item_id)

        if not item:
            return {"message": "Item not found."}, 404

        data = request.get_json()
        updated_item = ItemManager.update(data, item)

        return ItemResponseSchema().dump(updated_item), 200

    def delete(self, item_id):
        item = ItemManager.get_item_by_id(item_id)

        if not item:
            return {"message": "Item not found."}, 404

        ItemManager.delete(item)

        return {"message": "Item deleted successfully."}, 200


