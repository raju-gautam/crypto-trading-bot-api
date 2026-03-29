from fastapi import FastAPI
from app.routes import order

# Create FastAPI app
app = FastAPI()

app.include_router(order.router)

@app.get("/")
def home():
    return {"message": "My first Trading Bot API"}
