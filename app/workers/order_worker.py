from sqlalchemy.orm import Session
from app.models.order import Order


def dispatch_order(
    db: Session,
    order_id: int,
    rider_id: int
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        return None

    order.rider_id = rider_id
    order.status = "DISPATCHED"

    db.commit()
    db.refresh(order)

    return order