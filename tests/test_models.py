from app.models.user import User
from app.models.order import Order
from app.models.tracking import Tracking


def test_models_exist():
    assert User.__tablename__ == "users"
    assert Order.__tablename__ == "orders"
    assert Tracking.__tablename__ == "tracking"