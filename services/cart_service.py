from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Cart Service", version="1.0.0")

class CartItem(BaseModel):
    item: str
    quantity: int

CART: list[tuple[str,int]] = []

@app.post("/cart/add")
def add_to_cart(ci: CartItem):
    CART.append((ci.item, int(ci.quantity)))
    return {"message": f"Added {ci.quantity} {ci.item}(s) to cart.", "count": len(CART)}

@app.get("/cart")
def read_cart():
    return {"items": [{"item": i, "quantity": q} for i, q in CART]}
