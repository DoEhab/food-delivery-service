# schemas.py
from pydantic import BaseModel


class OrderCreate(BaseModel):
    item: str
    quantity: int


class OrderResponse(BaseModel):
    id: int
    item: str
    quantity: int

    class Config:
        orm_mode = True  # allows SQLAlchemy objects to be converted to JSON
