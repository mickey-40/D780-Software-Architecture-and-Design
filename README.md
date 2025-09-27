# Grocery System — Microservices Refactor (Python, FastAPI)


- Name: Mickey Arnold
- Student ID: 012629615
- Python: 3.10+ (tested 3.11)
- Frameworks: FastAPI, Uvicorn, httpx

## Services & Ports
- Inventory Service — `services/inventory_service.py` on :5001
- Payment Service — `services/payment_service.py` on :5002
- Cart Service — `services/cart_service.py` on :5003
- Orchestrator — `orchestrator/orchestrator_service.py` on :5000

## Install
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Run (four terminals)
```bash
uvicorn services.inventory_service:app --port 5001
uvicorn services.payment_service:app --port 5002
uvicorn services.cart_service:app --port 5003
uvicorn orchestrator.orchestrator_service:app --port 5000
```

## Test Cases (curl)
```bash
curl -X PUT http://localhost:5001/inventory/Laptop -H "Content-Type: application/json" -d '{"quantity": 5}'
curl -X GET http://localhost:5001/inventory/Laptop
curl -X POST http://localhost:5000/checkout -H "Content-Type: application/json" -d '{"item":"Laptop","quantity":2,"method":"credit_card","amount":2000}'
```

## What Each File Does
- inventory_service.py: GET /inventory/{item}, PUT /inventory/{item}, POST /inventory/reserve
- payment_service.py: POST /pay (credit_card, paypal, gift_card)
- cart_service.py: POST /cart/add, GET /cart
- orchestrator_service.py: POST /checkout sequence

## Panopto Demo Script
1. Start all four services.
2. Run the three curl tests.
3. Narrate outputs and benefits: scalability, flexibility, maintainability.
