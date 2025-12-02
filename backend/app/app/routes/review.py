from fastapi import APIRouter
from app.app.controller.review_controller import get_review


router=APIRouter()


@router.get('/reviews')
def read_reviews():
    return get_review()
