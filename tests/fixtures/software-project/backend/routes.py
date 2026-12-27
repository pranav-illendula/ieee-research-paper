from dataclasses import dataclass


@dataclass
class Order:
    id: str
    status: str


def create_order(order_id: str) -> Order:
    return Order(order_id, "created")
