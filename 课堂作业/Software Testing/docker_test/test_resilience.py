import requests
import time
import subprocess
#容错性测试
def test_db_failure_recovery():
    # 1. 停掉数据库
    subprocess.run(["docker", "stop", "mysql_db"])
    time.sleep(2)

    # 2. 发送请求，期望返回错误码
    res = requests.post("http://127.0.0.1:5000/order", json={"item": "book", "qty": 1})
    assert res.status_code in (500, 503)

    # 3. 恢复数据库
    subprocess.run(["docker", "start", "mysql_db"])
    time.sleep(5)

    # 4. 再次发送请求，期望返回成功码
    res2 = requests.post("http://127.0.0.1:5000/order", json={"item": "book", "qty": 1})
    assert res2.status_code == 200
