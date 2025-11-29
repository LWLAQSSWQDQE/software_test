from flask import Flask, render_template, request, make_response, redirect, url_for

app = Flask(__name__)

# 模拟用户数据
USER_DATA = {"admin": "123456", "test": "test123"}

@app.route("/")
def index():
    # 默认跳转到登录页
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        remember = request.form.get("remember") == "on"

        # 校验逻辑
        if not username or not password:
            error = "用户名和密码均为必填项"
        elif username in USER_DATA and USER_DATA[username] == password:
            # 登录成功
            resp = make_response(render_template("success.html", user=username))
            if remember:
                # 设置 cookie 保存用户名
                resp.set_cookie("remember_user", username, max_age=7 * 24 * 3600)
            return resp
        else:
            # 登录失败
            error = "用户名或密码错误"

    # 返回登录页面，并传递错误信息
    remember_user = request.cookies.get('remember_user')
    return render_template("login.html", error=error, remember_user=remember_user)

@app.route("/logout")
def logout():
    # 返回登录页，不删除 cookie（保持"记住我"的功能）
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
