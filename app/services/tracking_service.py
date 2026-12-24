from sqlalchemy.orm import Session
from app.models.tracking import Tracking


def create_tracking_service(
    db: Session,
    order_id: int,
    rider_latitude: float,
    rider_longitude: float
):
    new_tracking = Tracking(
        order_id=order_id,
        rider_latitude=rider_latitude,
        rider_longitude=rider_longitude
    )

    db.add(new_tracking)
    db.commit()
    db.refresh(new_tracking)

    return new_tracking


def get_tracking_service(db: Session, order_id: int):
    return db.query(Tracking).filter(
        Tracking.order_id == order_id
    ).order_by(Tracking.updated_at.desc()).first()