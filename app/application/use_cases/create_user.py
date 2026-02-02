from app.domain.models.user import User
from app.domain.ports.user_repository import UserRepository

class CreateUser:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, id: int, name: str, email: str):
        user = User(id, name, email)
        self.repository.save(user)
        return user
