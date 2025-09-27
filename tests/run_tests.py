import httpx

def put_inventory(item, qty):
    r = httpx.put(f"http://localhost:5001/inventory/{item}", json={"quantity": qty}, timeout=5.0)
    print("PUT inventory:", r.status_code, r.json())

def get_inventory(item):
    r = httpx.get(f"http://localhost:5001/inventory/{item}", timeout=5.0)
    print("GET inventory:", r.status_code, r.json())

def checkout(item, qty, method, amount):
    r = httpx.post("http://localhost:5000/checkout",
                json={"item": item, "quantity": qty, "method": method, "amount": amount},
                timeout=10.0)
    print("POST checkout:", r.status_code, r.json())

if __name__ == "__main__":
    put_inventory("Laptop", 5)
    get_inventory("Laptop")
    checkout("Laptop", 2, "credit_card", 2000)
