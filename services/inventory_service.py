from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Inventory Service", version="1.0.0")

class Quantity(BaseModel):
    quantity: int

STOCK: dict[str, int] = {}

@app.get("/inventory/{item}")
def get_inventory(item: str):
    return {"item": item, "stock": STOCK.get(item, 0)}

@app.put("/inventory/{item}")
def put_inventory(item: str, payload: Quantity):
    STOCK[item] = STOCK.get(item, 0) + int(payload.quantity)
    return {"message": f"{item} stock updated."}

class ReserveRequest(BaseModel):
    item: str
    quantity: int

@app.post("/inventory/reserve")
def reserve_stock(req: ReserveRequest):
    current = STOCK.get(req.item, 0)
    if current < req.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")
    STOCK[req.item] = current - req.quantity
    return {"item": req.item, "reserved": req.quantity, "remaining": STOCK[req.item]}
