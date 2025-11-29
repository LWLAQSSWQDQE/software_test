# file: app.py
from flask import Flask, request, jsonify

app = Flask(__name__)
users = {}

@app.route("/register", methods=["POST"])
def register():
    username = request.json.get("username")
    password = request.json.get("password")
    if username in users:
        return jsonify({"error": "用户已存在"}), 400
    users[username] = password
    return jsonify({"success": True}), 200

@app.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")
    if users.get(username) != password:
        return jsonify({"error": "用户名或密码错误"}), 400
    return jsonify({"success": True}), 200

if __name__ == "__main__":
    app.run()