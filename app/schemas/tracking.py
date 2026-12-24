from pydantic import BaseModel
from datetime import datetime


class TrackingCreate(BaseModel):
    order_id: int
    rider_latitude: float
    rider_longitude: float


class TrackingResponse(BaseModel):
    id: int
    order_id: int
    rider_latitude: float | None
    rider_longitude: float | None
    updated_at: datetime | None

    class Config:
        from_attributes = True