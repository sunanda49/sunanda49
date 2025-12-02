from fastapi import APIRouter
from app.app.controller.order_controller import get_order



router = APIRouter()

@router.get('/orders')
def read_orders():
    return get_order()
