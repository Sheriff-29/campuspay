from campuspay.exceptions import (
    DuplicateAccountError,
    AccountNotFoundError,
    InsufficientFundsError,
)


class WalletRepository:
    def __init__(self):
        self._wallets = {}

    def add_wallet(self, wallet):
        if wallet.student_id in self._wallets:
            raise DuplicateAccountError(wallet.student_id)

        self._wallets[wallet.student_id] = wallet

    def get_wallet(self, student_id):
        if student_id not in self._wallets:
            raise AccountNotFoundError(student_id)

        return self._wallets[student_id]

    def clear(self):
        self._wallets.clear()

    def count(self):
        return len(self._wallets)

    def transfer(self, from_id, to_id, amount_cents):
        if amount_cents <= 0:
            raise ValueError("Amount must be positive")

        sender = self.get_wallet(from_id)
        receiver = self.get_wallet(to_id)

        if sender.balance_cents < amount_cents:
            raise InsufficientFundsError("Insufficient funds")

        sender.balance_cents -= amount_cents
        receiver.balance_cents += amount_centsclass WalletRepository:
    def add_wallet(self, wallet):
        raise NotImplementedError

    def get_wallet(self, student_id):
        raise NotImplementedError

    def clear(self):
        pass

    def count(self):
        raise NotImplementedError

    def transfer(self, from_id, to_id, amount_cents):
        raise NotImplementedError
