from fastapi import APIRouter
from app.infrastructure.repositories.order_repo_memory import OrderRepositoryMemory
from app.application.use_cases.create_order import CreateOrder
from app.application.use_cases.list_orders import ListOrders

router = APIRouter()
repo = OrderRepositoryMemory()

@router.post("/orders")
def create_order(id: int, user_id: int, product: str, quantity: int):
    use_case = CreateOrder(repo)
    return use_case.execute(id, user_id, product, quantity)

@router.get("/orders")
def list_orders():
    use_case = ListOrders(repo)
    return use_case.execute()
