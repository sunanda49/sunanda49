from fastapi import APIRouter
from app.app.controller.user_controller import get_user

router=APIRouter()

@router.get('/users')
def read_users():
    return get_user()