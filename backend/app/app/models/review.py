# app/models/user_model.py
from pydantic import BaseModel

class review(BaseModel):
    id: int
    name: str


