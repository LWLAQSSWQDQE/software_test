# file: locustfile.py
from locust import HttpUser, task, between
import random

class WebsiteUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def register_user(self):
        uid = random.randint(1000, 9999)
        self.client.post("/register", json={"username": f"user{uid}", "password": "pass123"})
