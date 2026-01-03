
from flask import render_template, url_for, Flask, request,jsonify
from flask.views import MethodView
from flask_smorest import Blueprint
import uuid

from schemas import ItemSchema


blp = Blueprint("items", __name__, description = "Operations on items")
items = [
    {
            "id": "bb7ba37e-386a-48d7-8d90-092bc3d20f65",
            "firstName": "Ronik",
            "surName": "Dhaduk",
            "price" : 200
    },
]

@blp.route("/item")
class Item(MethodView):
    def get(self):
        try:
            id = request.args.get('id')
            first_name = request.args.get('firstName')
            if id == None and first_name == None:
                return jsonify({"status": True,"data": items}), 200            
            for item in items:
                if (item['firstName'] == first_name and item['id'] == id):
                    return jsonify({"status": True,"data": [item]}), 200
            return jsonify({"status": False,"message": "Record doesn't exist"}), 404
        except KeyError:
            return jsonify({"status": False,"message": "Key Not Match"}), 404

    @blp.arguments(ItemSchema)
    def put(self, request_data):
            id = request.args.get('id')
            if id == None:
                  return {"status" : False,"message" : "Given id not found"}, 404
            for item in items:
                if item['id'] == id:
                    item['firstName'] = request_data['firstName']
                    item['surName'] = request_data['surName']
                    item['price'] = request_data['price']
                    return {"status" : True,"message" : "Item updated SuccessFully"}, 200
            return {"status" : False,"message" : "Given Record doesn't exist"}, 404

    @blp.arguments(ItemSchema)
    def post(self, request_data):
            items.append({
                "id": str(uuid.uuid4()), # unique id generate
                "firstName": request_data['firstName'],
                "surName": request_data['surName'],
                "price" : 200
            })
            return {
                "status" : True,
                "message" : "Add Item SuccessFully"
            }

    def delete(self):
            id = request.args.get('id')
            if id == None:
                return {"status" : False,"message" : "Given id not found"}, 404   
            for item in items:
                 if item["id"] == id:
                    items.remove(item)
                    return {"status": True, "message": "Item Deleted Successfully"}, 200
            return {"status": False, "message": "Given Record doesn't exist"}, 404
            
    