# app/models/user_model.py
from pydantic import BaseModel

class Order(BaseModel):
    id: int
    name: str
