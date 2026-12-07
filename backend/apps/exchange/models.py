"""Exchange offers domain."""
from django.conf import settings
from django.db import models

from core.models import TimeStampedUUIDModel


class ExchangeOffer(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        REJECTED = "rejected", "Rejected"
        CANCELLED = "cancelled", "Cancelled"
        COMPLETED = "completed", "Completed"

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_exchanges",
    )
    receiver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="received_exchanges",
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True
    )
    expires_at = models.DateTimeField()
    sender_confirmed = models.BooleanField(default=False)
    receiver_confirmed = models.BooleanField(default=False)


class ExchangeItem(TimeStampedUUIDModel):
    class Side(models.TextChoices):
        OFFERED = "offered", "Offered"
        REQUESTED = "requested", "Requested"

    offer = models.ForeignKey(
        ExchangeOffer, on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, related_name="exchange_items"
    )
    side = models.CharField(max_length=20, choices=Side.choices)
    quantity = models.PositiveIntegerField(default=1)


class ExchangeHistory(TimeStampedUUIDModel):
    offer = models.ForeignKey(
        ExchangeOffer, on_delete=models.CASCADE, related_name="history"
    )
    status = models.CharField(max_length=20)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="exchange_actions",
    )
