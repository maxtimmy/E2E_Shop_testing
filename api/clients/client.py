import os
import httpx

BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")
AUTH = os.getenv("AUTH_TOKEN")

class API:
    def __init__(self, base_url: str | None = None, token: str | None = None):
        self.base_url = base_url or BASE_URL
        self.token = token or AUTH
        headers = {"Authorization": self.token} if self.token else {}
        self.client = httpx.Client(base_url=self.base_url, headers=headers, timeout=10.0)

    def products(self, params=None):
        return self.client.get("/products", params=params)

    def add_to_cart(self, item: dict):
        return self.client.post("/cart", json=item)

    def create_order(self, data: dict):
        return self.client.post("/orders", json=data)

    def get_order(self, order_id: int):
        return self.client.get(f"/orders/{order_id}")

    def delete_order(self, order_id: int):
        return self.client.delete(f"/orders/{order_id}")

    def close(self):
        self.client.close()
