
import pytest

from campuspay import Wallet, WalletRepository


@pytest.fixture
def empty_repo():
    repo = WalletRepository()
    yield repo
    repo.clear()


@pytest.fixture
def funded_repo():
    repo = WalletRepository()
    repo.add_wallet(Wallet("alice", 5000, "boursier"))
    repo.add_wallet(Wallet("bob", 2000, "standard"))

    yield repo

    repo.clear()
