from fastapi import FastAPI
from sqlalchemy import text

from app.database import Base, engine
from app.models.user import User
from app.models.order import Order
from app.routes.auth import router as auth_router
from app.routes.orders import router as orders_router
from app.models.tracking import Tracking
from app.routes.tracking import router as tracking_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tomato Live",
    description="Order Dispatch and Live Tracking Backend",
    version="1.0.0"
)
app.include_router(auth_router)
app.include_router(orders_router)
app.include_router(tracking_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Tomato Live",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/db-check")
def database_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {
            "database": "Connected successfully"
        }
    except Exception as e:
        return {
            "database": "Connection failed",
            "error": str(e)
        }