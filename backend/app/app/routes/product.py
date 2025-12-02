from fastapi import APIRouter
from app.app.controller.product_controller import get_product


router=APIRouter()

@router.get('/products')
def read_products():
    return get_product()
