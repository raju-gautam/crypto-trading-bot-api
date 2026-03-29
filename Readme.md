# Simplified Trading Bot (FastAPI)

## Project Overview
Ye project ek **Simplified Trading Bot API** hai jo Python FastAPI use karke banaya  hai.  
Iska main purpose hai **Binance Futures Testnet jaisa trading system simulate karna**.

User API ke through:
- Order place kar sakta hai (BUY / SELL)
- Orders dekh sakta hai
- Order status check kar sakta hai

## Tech Stack
- Python 3
- FastAPI
- Pydantic
- Uvicorn
- Logging

---

## Project Structurex
app/
 ├── main.py   # Main FastAPI
 ├── routes/   # API routes 
 ├── schemas/  # Request validation (Pydantic) 
 |── models/   # Database models
 ├── services/ # Business logic 
 ├── utils/    # Helper files (DB, logger) 
 └── logs/     # Log files

  ## Install Dependencies
     pip install fastapi uvicorn pydantic python-dotenv

  ## Run the Server
     uvicorn app.main:app --reload

  ## API Documentation
     http://127.0.0.1:8000/docs

  ## API Endpoints
     1. Create Order
        POST/orders

        Request Body:
        {
        "symbol": "XAUUSD",
        "side": "SELL",
        "order_type": "MARKET",
        "quantity": 10,
        "price": 5
        }
     
        Response Body:
       {
       "message": "Order created",
       "order": {
       "id": "4d9b60dd-e82f-4376-9d36-28d0f3abfd48",
       "symbol": "XAUUSD",
       "side": "SELL",
       "type": "MARKET",
       "quantity": 10,
       "price": 5,
       "status": "FILLED"
        }
       }

     2.Get All Orders

        GET/orders

        Response Body:
        [
        {
        "id": "4d9b60dd-e82f-4376-9d36-28d0f3abfd48",
        "symbol": "XAUUSD",
        "side": "SELL",
        "type": "MARKET",
        "quantity": 10,
        "price": 5,
        "status": "FILLED"
        },
        ]



      








