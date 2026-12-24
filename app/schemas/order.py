from pydantic import BaseModel
from datetime import datetime


class OrderCreate(BaseModel):
    restaurant_id: int
    total_amount: float
    delivery_address: str


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    restaurant_id: int | None
    rider_id: int | None
    total_amount: float
    status: str
    delivery_address: str
    created_at: datetime | None

    class Config:
        from_attributes = True