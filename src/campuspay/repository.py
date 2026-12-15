class WalletRepository:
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
