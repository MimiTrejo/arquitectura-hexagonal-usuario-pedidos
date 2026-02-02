from fastapi import FastAPI
from app.infrastructure.api.user_router import router as user_router
from app.infrastructure.api.order_router import router as order_router

app = FastAPI(title="Hexagonal - Usuarios y Pedidos")

app.include_router(user_router)
app.include_router(order_router)
