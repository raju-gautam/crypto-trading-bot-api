from fastapi import APIRouter
from app.schemas.order import OrderCreate
from app.utilis import db
orders = db.orders
import uuid
import logging

#logger setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

orders = db.orders

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/")
def create_order(order: OrderCreate):

    #validation
    if order.side.upper() not in ["BUY", "SELL"]:
        logger.error("Invalid side")
        return {"error": "Invalid side"}

    new_order = {
        "id": str(uuid.uuid4()),
        "symbol": order.symbol,
        "side": order.side,
        "type": order.order_type,
        "quantity": order.quantity,
        "price": order.price,
        "status": "FILLED" if order.order_type == "MARKET" else "OPEN"
    }

    orders.append(new_order)
    return {"message": "Order created", "order": new_order}


@router.get("/")
def get_orders():
    return {"orders": orders}






