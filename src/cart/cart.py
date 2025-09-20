# cart/cart.py
# Refactor of original Cart Singleton -> Iterator
# New pattern: Iterator; removed Singleton to allow per-user carts.

from typing import Iterator, List, Tuple

class Cart:
    """Per-user cart with iterable items.

    CHANGES vs. original:
    - Removed Singleton (__new__ and class-level _instance).
    - Items are instance state, enabling multiple carts.
    - Implemented __iter__ for clean traversal.
    """
    def __init__(self) -> None:
        self._items: List[Tuple[str, int]] = []

    def add_item(self, item: str, quantity: int) -> None:
        self._items.append((item, quantity))
        print(f"Added {quantity} {item}(s) to cart.")

    def __iter__(self) -> Iterator[Tuple[str, int]]:
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)
