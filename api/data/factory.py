from dataclasses import dataclass, field
from random import randint, choice
from faker import Faker

fake = Faker()

@dataclass
class OrderData:
    user_id: int = field(default_factory=lambda: randint(1000, 9999))
    product_id: int = field(default_factory=lambda: randint(1, 100))
    qty: int = field(default_factory=lambda: randint(1, 3))

    def cart_item(self) -> dict:
        return {"product_id": self.product_id, "qty": self.qty}

    def order(self) -> dict:
        return {"user_id": self.user_id, "items": [{"product_id": self.product_id, "qty": self.qty}]}

def valid_order() -> dict:
    return OrderData().order()

def invalid_order_negative_qty() -> dict:
    data = valid_order()
    data["items"][0]["qty"] = -1
    return data
