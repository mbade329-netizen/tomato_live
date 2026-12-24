from sqlalchemy.orm import Session
from app.models.order import Order


def create_order_service(
    db: Session,
    customer_id: int,
    restaurant_id: int,
    total_amount: float,
    delivery_address: str
):
    new_order = Order(
        customer_id=customer_id,
        restaurant_id=restaurant_id,
        total_amount=total_amount,
        delivery_address=delivery_address,
        status="PLACED"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order


def get_order_service(db: Session, order_id: int):
    return db.query(Order).filter(
        Order.id == order_id
    ).first()
