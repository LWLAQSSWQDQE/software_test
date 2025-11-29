import pytest
import requests
import multiprocessing
import time
from checkout_service import app   # 这里就能成功导入了

def run_server():
    app.run(port=5000)

@pytest.fixture(scope="module")
def test_server():
    p = multiprocessing.Process(target=run_server)
    p.start()
    time.sleep(1)
    yield
    p.terminate()

def test_checkout_total(test_server):
    data = {"items": [{"price": 20, "quantity": 3}]}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 200
    assert res.json()["total"] == 60

def test_checkout_empty_cart(test_server):
    data = {"items": []}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 400
    assert "error" in res.json()
