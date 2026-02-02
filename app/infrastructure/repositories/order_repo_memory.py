from app.domain.ports.order_repository import OrderRepository

class OrderRepositoryMemory(OrderRepository):
    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)

    def get_all(self):
        return self.orders
