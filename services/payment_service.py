from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Payment Service", version="1.0.0")

class PaymentRequest(BaseModel):
    method: str
    amount: float

SUPPORTED = {"credit_card", "paypal", "gift_card"}

@app.post("/pay")
def pay(req: PaymentRequest):
    method = req.method.lower()
    if method not in SUPPORTED:
        raise HTTPException(status_code=400, detail=f"Unsupported method: {req.method}")
    nice = "Credit Card" if method == "credit_card" else "PayPal" if method == "paypal" else "Gift Card"
    return {"message": f"Processed {req.amount} via {nice}."}
