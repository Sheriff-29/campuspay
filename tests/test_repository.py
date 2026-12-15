
import pytest

from campuspay import (
    Wallet,
    DuplicateAccountError,
    AccountNotFoundError,
    InsufficientFundsError,
)


def test_add_and_get_wallet(empty_repo):
    wallet = Wallet("alice", 5000, "boursier")

    empty_repo.add_wallet(wallet)

    assert empty_repo.get_wallet("alice") == wallet
    assert empty_repo.count() == 1


def test_add_duplicate_wallet_raises(funded_repo):
    with pytest.raises(DuplicateAccountError):
        funded_repo.add_wallet(Wallet("alice", 1000))


def test_get_unknown_wallet_raises(empty_repo):
    with pytest.raises(AccountNotFoundError):
        empty_repo.get_wallet("unknown")


def test_successful_transfer(funded_repo):
    funded_repo.transfer("alice", "bob", 1500)

    assert funded_repo.get_wallet("alice").balance_cents == 3500
    assert funded_repo.get_wallet("bob").balance_cents == 3500


def test_insufficient_funds_transfer(funded_repo):
    with pytest.raises(InsufficientFundsError):
        funded_repo.transfer("bob", "alice", 9999)

    assert funded_repo.get_wallet("alice").balance_cents == 5000
    assert funded_repo.get_wallet("bob").balance_cents == 2000


def test_transfer_from_unknown_account(funded_repo):
    with pytest.raises(AccountNotFoundError):
        funded_repo.transfer("unknown", "bob", 1000)


def test_transfer_to_unknown_account(funded_repo):
    with pytest.raises(AccountNotFoundError):
        funded_repo.transfer("alice", "unknown", 1000)
