from fastapi import APIRouter
from app.infrastructure.repositories.user_repo_memory import UserRepositoryMemory
from app.application.use_cases.create_user import CreateUser
from app.application.use_cases.list_users import ListUsers

router = APIRouter()
repo = UserRepositoryMemory()

@router.post("/users")
def create_user(id: int, name: str, email: str):
    use_case = CreateUser(repo)
    return use_case.execute(id, name, email)

@router.get("/users")
def list_users():
    use_case = ListUsers(repo)
    return use_case.execute()
