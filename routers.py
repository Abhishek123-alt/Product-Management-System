from fastapi import APIRouter
from users.routers import router as user_router
from products.routers import router as product_router

api_router = APIRouter()

api_router.include_router(user_router)
api_router.include_router(product_router)