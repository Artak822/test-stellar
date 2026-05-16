from flask import Flask, request
from pymongo import MongoClient

app = Flask(__name__)
client = MongoClient("mongodb://localhost:27017/")
db = client["appdb"]

@app.route("/user")
def get_user():
    username = request.args.get("username")
    password = request.args.get("password")
    user = db.users.find_one({"username": username, "password": password})
    return str(user)

@app.route("/search")
def search():
    query = request.get_json()
    name_filter = query.get("name")
    results = db.products.find({"name": name_filter})
    return str(list(results))

@app.route("/admin/users")
def admin_filter():
    raw_filter = request.get_json()
    results = db.users.find(raw_filter)
    return str(list(results))
