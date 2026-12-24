from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.tracking import Tracking
from app.models.order import Order
from app.schemas.tracking import TrackingCreate, TrackingResponse

router = APIRouter(
    prefix="/tracking",
    tags=["Live Tracking"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=TrackingResponse)
def update_tracking(
    tracking: TrackingCreate,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.id == tracking.order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    new_tracking = Tracking(
        order_id=tracking.order_id,
        rider_latitude=tracking.rider_latitude,
        rider_longitude=tracking.rider_longitude
    )

    db.add(new_tracking)
    db.commit()
    db.refresh(new_tracking)

    return new_tracking


@router.get("/{order_id}", response_model=TrackingResponse)
def get_tracking(
    order_id: int,
    db: Session = Depends(get_db)
):
    tracking = db.query(Tracking).filter(
        Tracking.order_id == order_id
    ).order_by(Tracking.updated_at.desc()).first()

    if not tracking:
        raise HTTPException(
            status_code=404,
            detail="Tracking information not found"
        )

    return tracking