# inventory/inventory.py
# Refactor of original Inventory Strategy -> Repository
# New pattern: Repository; separates storage from domain operations.

from typing import Protocol, Dict

class InventoryRepository(Protocol):
    def get(self, item: str) -> int: ...
    def add(self, item: str, quantity: int) -> None: ...
    def remove(self, item: str, quantity: int) -> bool: ...

class InMemoryInventoryRepository:
    def __init__(self) -> None:
        self._stock: Dict[str, int] = {}

    def get(self, item: str) -> int:
        return self._stock.get(item, 0)

    def add(self, item: str, quantity: int) -> None:
        self._stock[item] = self.get(item) + quantity
        print(f"Added {quantity} {item}(s) to inventory.")

    def remove(self, item: str, quantity: int) -> bool:
        if self.get(item) >= quantity:
            self._stock[item] = self.get(item) - quantity
            print(f"Removed {quantity} {item}(s) from inventory.")
            return True
        print(f"Not enough {item} in stock to remove {quantity} units.")
        return False

class InventoryService:
    """Coordinates domain operations using a repository.

    CHANGES vs. original:
    - Replaced operation-specific strategies with a repository abstraction.
    - Service layer focuses on domain behavior (add/remove/query).
    - Storage choice is swappable (in-memory, DB, API) without service changes.
    """
    def __init__(self, repo: InventoryRepository) -> None:
        self._repo = repo

    def add_item(self, item: str, quantity: int) -> None:
        self._repo.add(item, quantity)

    def remove_item(self, item: str, quantity: int) -> bool:
        return self._repo.remove(item, quantity)

    def on_hand(self, item: str) -> int:
        return self._repo.get(item)
