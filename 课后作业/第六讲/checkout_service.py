from flask import Flask, request, jsonify

# 创建 Flask 应用
app = Flask(__name__)

@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.get_json()
    items = data.get("items", [])
    if not items:
        return jsonify({"error": "empty cart"}), 400

    try:
        total = sum(i["price"] * i["quantity"] for i in items)
    except Exception:
        return jsonify({"error": "invalid data"}), 400

    return jsonify({"total": total, "status": "ok"}), 200

# 仅在直接运行时启动服务
if __name__ == "__main__":
    app.run(port=5000)
