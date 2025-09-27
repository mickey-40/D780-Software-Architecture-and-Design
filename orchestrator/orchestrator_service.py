from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

INVENTORY_URL = "http://localhost:5001"
PAYMENT_URL = "http://localhost:5002"
CART_URL = "http://localhost:5003"

app = FastAPI(title="Orchestrator Service", version="1.0.0")

class CheckoutRequest(BaseModel):
    item: str
    quantity: int
    method: str
    amount: float

@app.post("/checkout")
def checkout(req: CheckoutRequest):
    with httpx.Client(timeout=5.0) as client:
        inv_resp = client.get(f"{INVENTORY_URL}/inventory/{req.item}")
        inv_resp.raise_for_status()
        stock = inv_resp.json().get("stock", 0)
        if stock < req.quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")

        res = client.post(f"{INVENTORY_URL}/inventory/reserve", json={"item": req.item, "quantity": req.quantity})
        if res.status_code >= 400:
            try:
                detail = res.json().get("detail", "Inventory error")
            except Exception:
                detail = "Inventory error"
            raise HTTPException(status_code=res.status_code, detail=detail)

        client.post(f"{CART_URL}/cart/add", json={"item": req.item, "quantity": req.quantity})

        pay = client.post(f"{PAYMENT_URL}/pay", json={"method": req.method, "amount": req.amount})
        if pay.status_code >= 400:
            try:
                detail = pay.json().get("detail", "Payment error")
            except Exception:
                detail = "Payment error"
            raise HTTPException(status_code=pay.status_code, detail=detail)

    msg = pay.json().get("message", "OK")
    return {"message": msg}
