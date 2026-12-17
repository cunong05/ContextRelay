"""ContextRelay demo harness.

Synthetic duplicate-payment scenario. The payment ledger below is a
deterministic model used for the quality gate. Meko calls live in
meko_client.py and are only made when credentials are configured.
"""

from dataclasses import dataclass, field


@dataclass
class PaymentLedger:
    """One payment per order, enforced by an idempotency key."""

    payments: dict = field(default_factory=dict)

    def charge(self, order_id: str, amount_cents: int, idempotency_key: str) -> dict:
        if idempotency_key in self.payments:
            return self.payments[idempotency_key]
        record = {
            "order_id": order_id,
            "amount_cents": amount_cents,
            "idempotency_key": idempotency_key,
        }
        self.payments[idempotency_key] = record
        return record


def buggy_key(order_id: str, attempt: int) -> str:
    """The original bug: a fresh key per attempt, so retries double charge."""
    return f"{order_id}-attempt-{attempt}"


def fixed_key(order_id: str, attempt: int) -> str:
    """The promoted lesson: derive the key from the order id only."""
    return f"order:{order_id}"


def run_scenario(key_fn) -> dict:
    ledger = PaymentLedger()
    first = ledger.charge("ORD-1001", 2500, key_fn("ORD-1001", 1))
    retry = ledger.charge("ORD-1001", 2500, key_fn("ORD-1001", 2))
    return {
        "charges": len(ledger.payments),
        "same_record": first is retry,
        "quality_pass": len(ledger.payments) == 1 and first is retry,
    }


LESSON = (
    "FIX: Synthetic demo lesson. Duplicate payment root cause was an "
    "idempotency key generated per attempt instead of per order. Rule: "
    "derive the idempotency key from the order id so retries collapse "
    "into one payment. Evidence: synthetic regression test passed."
)


if __name__ == "__main__":
    print("buggy:", run_scenario(buggy_key))
    print("fixed:", run_scenario(fixed_key))
