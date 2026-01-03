# python -m venv .venv
# pip install Flask (or) pip install -r .\requirements.txt
# flask run
# 1)command se docker run kare==> docker run -p 5005:5000 rest-apis
# 2)command se docker run kare==> docker run -dp 5005:5000 rest-apis
# 3)(docker me image build karne ke liye) docker build -t new-apis .
# 4) live docker (window keliye) run karta he ==> docker run -dp 5000:5000 -w /app -v "D:\first_api:/app" new-apis

from flask import Flask, render_template
from resources.item import blp as ItemBluePrint
from flask_smorest import Api

app = Flask(
    __name__, 
    static_folder="css_dir",  # css_dir or static foleder in style.css working
    static_url_path="/css" #/css/style.css
)


app.config["PROPAGATE_EXCEPTIONS"] = True
app.config["API_TITLE"] = "Items Rest API"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"
app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

api = Api(app)
api.register_blueprint(ItemBluePrint)

# items = [
#     {
#             "firstName": "Ronik",
#             "id": "bb7ba37e-386a-48d7-8d90-092bc3d20f65",
#             "surName": "Dhaduk"
#     },
# ]

# # @app.get('/')   # http://127.0.0.1:5000
# # def home():
# #     return redirect(url_for('home_page'))

@app.get('/')
def home_page():
    return render_template('index.html')

# @app.get('/get-items')   # http://127.0.0.1:5000/get-items
# def get_items():
#     return {
#     "status" : True,
#     "message" : "Data Fetched Successfully",
#     "items" : items,
# }

# # dynamic url
# @app.get('/get-item/<string:id>')   # http://127.0.0.1:5000/get-item/test
# def get_item(id):
#     for item in items:
#         if id == item['id']:
#             return item
#     return {"message" : "Record doesn't  exist"}

# # query param
# @app.get('/get-item-query-param')
# def get_item_param():
#     id = request.args.get('id')
#     first_name = request.args.get('firstName')

#     for item in items:
#         if (
#             item['firstName'] == first_name and
#             item['id'] == id
#         ):
#             return jsonify({
#                 "status": True,
#                 "data": item
#             }), 200

#     return jsonify({
#         "status": False,
#         "message": "Record doesn't exist"
#     }), 404

# @app.post('/add-items')
# def add_item():
#     request_data = request.get_json()
#     if "firstName" not in request_data or "surName" not in request_data:
#         return {"message" : "firstName and surName must be included in body"}, 400
#      # unique id generate
#     request_data['id'] = str(uuid.uuid4())

#     items.append(request_data)
#     return {
#         "status" : True,
#         "message" : "Add Item SuccessFully"
#     }

# @app.put('/update-item')
# def update_item():
#     request_data = request.get_json()
#     if request_data['id'] != "":
#         for item in items:
#             if item['id'] == request_data['id']:
#                 if "firstName" not in request_data or "surName" not in request_data:
#                     return {"message" : "firstName and surName must be included in body"}, 400
#                 item['firstName'] = request_data['firstName']
#                 item['surName'] = request_data['surName']
#                 return {"status" : True,"message" : "Item updated SuccessFully"}, 200
#         return {"status" : False,"message" : "Given Record doesn't exist"}, 404
#     return {"status" : False,"message" : "Given id not found"}, 404
    
# @app.delete('/delete-item')
# def delete_item():
#     id = request.args.get('id')
#     if id != "":
#         global items
#         original_len = len(items)

#         #Agar function True return kare → item rakh leta hai
#         # Agar False → item hata deta ha
#         items = list(filter(lambda item: item['id'] != id, items)) 

#         if len(items) < original_len:
#             return {"status": True, "message": "Item Deleted Successfully"}, 200

#         return {"status": False, "message": "Given Record doesn't exist"}, 404
#     return {"status" : False,"message" : "Given id not found"}, 404

    
