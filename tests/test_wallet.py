import pytest

from campuspay.wallet import Wallet, calculate_discount
from campuspay.exceptions import (
    NegativeBalanceError,
    InvalidProfileError,
)


def test_wallet_creation_valid():
    wallet = Wallet("alice", 5000)
    assert wallet.student_id == "alice"
    assert wallet.balance_cents == 5000
    assert wallet.profile == "standard"


def test_wallet_creation_negative_balance_raises():
    with pytest.raises(NegativeBalanceError):
        Wallet("alice", -100)


@pytest.mark.parametrize(
    "amount, profile, expected",
    [
        (1000, "boursier", 200),
        (1555, "boursier", 311),
        (1000, "standard", 0),
        (0, "boursier", 0),
        (0, "standard", 0),
    ],
)
def test_calculate_discount_valid(amount, profile, expected):
    assert calculate_discount(amount, profile) == expected


def test_calculate_discount_invalid_profile_raises():
    with pytest.raises(InvalidProfileError):
        calculate_discount(1000, "unknown")


def test_wallet_invalid_profile_raises():
    with pytest.raises(InvalidProfileError):
        Wallet("alice", 1000, "unknown")


def test_negative_discount_amount_raises():
    with pytest.raises(ValueError):
        calculate_discount(-100, "standard")