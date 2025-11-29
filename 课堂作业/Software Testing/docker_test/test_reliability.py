import time
import requests
#可靠性测试
def test_reliability():
    start = time.time()
    passed = 0
    failed = 0

    for i in range(1000):
        res = requests.post("http://127.0.0.1:5000/order", json={"item": "book", "qty": 1})
        if res.status_code in (200, 400):
            passed += 1
        else:
            failed += 1

    end = time.time()
    duration = end - start

    print(f"✅ 成功请求数: {passed}")
    print(f"❌ 失败请求数: {failed}")
    print(f"⏱️ 总运行时间: {duration:.2f} 秒")

    assert failed == 0, f"{failed} 请求失败"
