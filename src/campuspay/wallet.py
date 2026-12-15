
from dataclasses import dataclass

from campuspay.exceptions import NegativeBalanceError, InvalidProfileError


@dataclass
class Wallet:
    student_id: str
    balance_cents: int
    profile: str = "standard"

    def __post_init__(self):
        if self.balance_cents < 0:
            raise NegativeBalanceError("Balance cannot be negative")

        if self.profile not in ("standard", "boursier"):
            raise InvalidProfileError("Invalid student profile")


def calculate_discount(amount_cents: int, profile: str) -> int:
    if amount_cents < 0:
        raise ValueError("Amount cannot be negative")

    if profile == "boursier":
        return int(round(amount_cents * 0.20))

    if profile == "standard":
        return 0

    raise InvalidProfileError("Invalid student profile")
