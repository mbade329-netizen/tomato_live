from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.order import Order
from app.schemas.order import OrderCreate, OrderResponse

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    customer_id: int,
    db: Session = Depends(get_db)
):
    new_order = Order(
        customer_id=customer_id,
        restaurant_id=order.restaurant_id,
        total_amount=order.total_amount,
        delivery_address=order.delivery_address,
        status="PLACED"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order