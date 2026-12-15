from dataclasses import dataclass

@dataclass
class Wallet:
    student_id: str
    balance_cents: int
    profile: str = "standard"

    def __post_init__(self):
        pass

def calculate_discount(amount_cents: int, profile: str) -> int:
    raise NotImplementedError
