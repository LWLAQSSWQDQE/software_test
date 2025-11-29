import mysql.connector
from flask import Flask, request, jsonify

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="testdb"
    )

@app.route("/order", methods=["POST"])
def order():
    item = request.json.get("item")
    qty = request.json.get("qty", 1)

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        # 查询库存
        cursor.execute("SELECT stock FROM inventory WHERE item=%s", (item,))
        row = cursor.fetchone()

        if not row:
            return jsonify({"error": "不存在的商品"}), 400
        if row["stock"] < qty:
            return jsonify({"error": "库存不足"}), 400

        # 更新库存
        cursor.execute("UPDATE inventory SET stock=stock-%s WHERE item=%s", (qty, item))
        conn.commit()

        return jsonify({"success": True, "剩余库存": row["stock"] - qty})

    except Exception as e:
        # 数据库不可用时会进入这里
        return jsonify({"error": "数据库连接失败", "detail": str(e)}), 503
