from abc import ABC, abstractmethod
from app.domain.models.order import Order

class OrderRepository(ABC):

    @abstractmethod
    def save(self, order: Order):
        pass

    @abstractmethod
    def get_all(self):
        pass
