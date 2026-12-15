import os
import requests

from campuspay.wallet import calculate_discount
from campuspay.exceptions import (
    MissingApiKeyError,
    NotificationFailedError,
    InsufficientFundsError,
)


class PaymentService:
    DEFAULT_NOTIFICATION_URL = (
        "https://api.campuspay-notifications.internal/v1/notify"
    )

    def __init__(self, repo, notification_url=DEFAULT_NOTIFICATION_URL):
        self.repo = repo
        self.notification_url = notification_url

    def send_payment_notification(self, student_id, amount_cents, message):
        api_key = os.getenv("CAMPUSPAY_API_KEY")

        if not api_key:
            raise MissingApiKeyError("Missing CAMPUSPAY_API_KEY")

        try:
            response = requests.post(
                self.notification_url,
                json={
                    "student_id": student_id,
                    "amount_cents": amount_cents,
                    "message": message,
                },
                headers={"Authorization": f"Bearer {api_key}"},
                timeout=5,
            )
        except requests.exceptions.RequestException as exc:
            raise NotificationFailedError(
                "Failed to reach notification gateway"
            ) from exc

        if response.status_code != 200:
            raise NotificationFailedError("Notification gateway error")

        return True

    def pay_with_discount(self, student_id, amount_cents, item_name):
        wallet = self.repo.get_wallet(student_id)
        discount = calculate_discount(amount_cents, wallet.profile)
        charged = amount_cents - discount

        if wallet.balance_cents < charged:
            raise InsufficientFundsError("Insufficient funds")

        self.send_payment_notification(
            student_id, charged, f"Payment for {item_name}"
        )

        wallet.balance_cents -= charged
        return charged