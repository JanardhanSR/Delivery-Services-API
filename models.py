from pydantic import BaseModel
from typing import Optional

class OrderCreate(BaseModel):
    customer_name: str
    address: str
    phone: str
    item: str
    quantity: int
    price: float

class OrderUpdate(BaseModel):
    status: Optional[str] = None
    quantity: Optional[int] = None
    price: Optional[float] = None

class OrderResponse(OrderCreate):
    order_id: str
    status: str
