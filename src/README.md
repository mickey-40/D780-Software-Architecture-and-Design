# Grocery System Refactor (Python)

This folder contains Python refactors for D780 Task 1.

## Components & Patterns
- Cart: **Iterator** (removed Singleton)
- Payment: **Strategy** (registry-based selection)
- Inventory: **Repository** (decoupled storage)

## Quick Demo
```python
from cart.cart import Cart
from payment.payment import PaymentService
from inventory.inventory import InMemoryInventoryRepository, InventoryService

# Cart
cart = Cart()
cart.add_item("apple", 3)
for item, qty in cart:
    print(item, qty)

# Payment
svc = PaymentService()
svc.pay("credit_card", 19.99)

# Inventory
repo = InMemoryInventoryRepository()
inv = InventoryService(repo)
inv.add_item("apple", 10)
inv.remove_item("apple", 4)
print("On hand:", inv.on_hand("apple"))
```

## Git Steps (example)
```bash
git clone https://gitlab.com/wgu-gitlab-environment/student-repos/marnol34/d780-software-architecture-and-design.git
cd d780-software-architecture-and-design
git checkout -b working_branch
mkdir -p src
cp -R /path/to/this/folder/* src/
git add src
git commit -m "C2-C3: Python refactors (Iterator, Strategy, Repository)"
git push -u origin working_branch
```
