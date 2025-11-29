from flask import Flask, request, jsonify

app = Flask(__name__)

# 模拟用户接口
@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify({"users": ["Alice", "Bob", "Charlie"]})

# 模拟产品接口
@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify({"products": ["Laptop", "Phone", "Tablet"]})

# 模拟订单接口
@app.route("/api/orders", methods=["GET"])
def get_orders():
    return jsonify({"orders": ["Order1", "Order2", "Order3"]})

# 模拟登录接口
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if data and data.get("username") == "admin" and data.get("password") == "123":
        return jsonify({"status": "success"})
    return jsonify({"status": "fail"}), 401

# 模拟搜索接口
@app.route("/search", methods=["POST"])
def search():
    query = request.form.get("query", "")
    return jsonify({"result": f"搜索结果: {query}"})

# 新增首页 HTML 页面，供兼容性测试使用
@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>测试页面</title>
        <style>
            nav { background: #333; color: white; padding: 10px; }
            main { padding: 20px; }
        </style>
    </head>
    <body>
        <nav>导航栏</nav>
        <main>
            <form>
                <input type="text" name="username" placeholder="用户名">
                <input type="password" name="password" placeholder="密码">
                <button type="submit">提交</button>
            </form>
            <a href="/api/users">用户列表</a>
        </main>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
