# payment/payment.py
# Refactor of original Payment Factory -> Strategy
# New pattern: Strategy; selection via registry to avoid factory conditionals.

from typing import Protocol, Dict

class PaymentStrategy(Protocol):
    def process(self, amount: float) -> None: ...

class CreditCardStrategy:
    def process(self, amount: float) -> None:
        print(f"Processing {amount} via Credit Card.")

class PayPalStrategy:
    def process(self, amount: float) -> None:
        print(f"Processing {amount} via PayPal.")

class GiftCardStrategy:
    def process(self, amount: float) -> None:
        print(f"Processing {amount} via Gift Card.")

class PaymentService:
    """Selects and executes a PaymentStrategy by method key.

    CHANGES vs. original:
    - Replaced factory conditional with a registry dict (open/closed).
    - Introduced PaymentStrategy Protocol and concrete strategies.
    - Adding new methods = register another strategy.
    """
    def __init__(self, registry: Dict[str, PaymentStrategy] | None = None) -> None:
        self._registry: Dict[str, PaymentStrategy] = registry or {
            "credit_card": CreditCardStrategy(),
            "paypal": PayPalStrategy(),
            # "gift_card": GiftCardStrategy(),  # example extension
        }

    def register(self, method: str, strategy: PaymentStrategy) -> None:
        """Optionally allow runtime registration of new strategies."""
        self._registry[method] = strategy

    def pay(self, method: str, amount: float) -> None:
        try:
            strategy = self._registry[method]
        except KeyError:
            raise ValueError(f"Unsupported payment method: {method}")
        strategy.process(amount)
