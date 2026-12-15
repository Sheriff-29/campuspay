
import pytest
import requests

from campuspay import (
    PaymentService,
    MissingApiKeyError,
    NotificationFailedError,
)


def test_notification_missing_api_key_raises(monkeypatch, empty_repo):
    monkeypatch.delenv("CAMPUSPAY_API_KEY", raising=False)

    service = PaymentService(empty_repo)

    with pytest.raises(MissingApiKeyError):
        service.send_payment_notification(
            "alice", 1000, "Payment successful"
        )


def test_notification_success_mocked(monkeypatch, empty_repo):
    monkeypatch.setenv("CAMPUSPAY_API_KEY", "test_secret_123")

    class FakeResponse:
        status_code = 200

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    service = PaymentService(empty_repo)

    result = service.send_payment_notification(
        "alice", 1000, "Payment successful"
    )

    assert result is True


def test_notification_network_failure_handled(monkeypatch, empty_repo):
    monkeypatch.setenv("CAMPUSPAY_API_KEY", "test_secret_123")

    def fake_post(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Network down")

    monkeypatch.setattr(requests, "post", fake_post)

    service = PaymentService(empty_repo)

    with pytest.raises(
        NotificationFailedError,
        match="Failed to reach notification gateway",
    ):
        service.send_payment_notification(
            "alice", 1000, "Payment successful"
        )


def test_pay_with_discount_success(monkeypatch, funded_repo):
    monkeypatch.setenv("CAMPUSPAY_API_KEY", "test_secret_123")

    class FakeResponse:
        status_code = 200

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    service = PaymentService(funded_repo)

    service.pay_with_discount("alice", 1000, "Lunch")

    assert funded_repo.get_wallet("alice").balance_cents == 4200
