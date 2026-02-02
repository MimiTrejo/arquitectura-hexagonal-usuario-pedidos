from app.domain.models.order import Order

class CreateOrder:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, id: int, user_id: int, product: str, quantity: int):
        order = Order(id, user_id, product, quantity)
        self.repository.save(order)
        return order
