# app/models/user_model.py
from pydantic import BaseModel

class product(BaseModel):
    id: int
    name: str
