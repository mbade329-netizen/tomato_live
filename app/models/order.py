from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float
from sqlalchemy.sql import func
from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    restaurant_id = Column(Integer, nullable=True)

    rider_id = Column(Integer, nullable=True)

    total_amount = Column(Float, nullable=False)

    status = Column(
        String(30),
        default="PLACED",
        nullable=False
    )

    delivery_address = Column(String(255), nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )