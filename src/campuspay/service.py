class PaymentService:
    DEFAULT_NOTIFICATION_URL = "https://api.campuspay-notifications.internal/v1/notify"

    def __init__(self, repo, notification_url=DEFAULT_NOTIFICATION_URL):
        self.repo = repo
        self.notification_url = notification_url

    def send_payment_notification(self, student_id, amount_cents, message):
        raise NotImplementedError

    def pay_with_discount(self, student_id, amount_cents, item_name):
        raise NotImplementedError
