from db import db
from models.item import ItemModel

class ItemManager:
    @staticmethod
    def get_all():
        return ItemModel.query.all()

    @staticmethod
    def get_item_by_id(item_id):
        return ItemModel.query.filter_by(id_item=item_id).first()

    @staticmethod
    def get_items_by_category(category_id):
        return ItemModel.query.filter_by(category_id=category_id).first()

    @staticmethod
    def get_items_by_employee(employee_id):
        return ItemModel.query.filter_by(employee_id=employee_id).first()

    @staticmethod
    def create(data):
        item = ItemModel(**data)
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def update(data,  item):
       if 'description' in data:
           item.description = data["description"]

       if 'location' in data:
           item.location = data["location"]

       db.session.commit()
       return item

    @staticmethod
    def delete(item):
        db.session.delete(item)
        db.session.commit()
