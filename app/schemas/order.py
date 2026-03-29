from pydantic import BaseModel

class OrderCreate(BaseModel):
    symbol: str
    side: str          # BUY / SELL
    order_type: str    # MARKET / LIMIT
    quantity: int
    price: float = None

from pydantic import BaseModel

class Order(BaseModel):
    side: str