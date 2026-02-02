from abc import ABC, abstractmethod
from app.domain.models.user import User

class UserRepository(ABC):

    @abstractmethod
    def save(self, user: User):
        pass

    @abstractmethod
    def get_all(self):
        pass
