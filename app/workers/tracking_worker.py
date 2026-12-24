from sqlalchemy.orm import Session
from app.models.tracking import Tracking


def update_rider_location(
    db: Session,
    order_id: int,
    latitude: float,
    longitude: float
):
    tracking = Tracking(
        order_id=order_id,
        rider_latitude=latitude,
        rider_longitude=longitude
    )

    db.add(tracking)
    db.commit()
    db.refresh(tracking)

    return tracking