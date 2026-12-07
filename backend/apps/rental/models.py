"""Rental domain — next release (schema ready)."""
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

from core.models import TimeStampedUUIDModel


class RentalListing(TimeStampedUUIDModel):
    product = models.OneToOneField(
        "products.Product", on_delete=models.CASCADE, related_name="rental_listing"
    )
    daily_price = models.DecimalField(
        max_digits=14, decimal_places=2, validators=[MinValueValidator(0)]
    )
    min_days = models.PositiveIntegerField(default=1)
    max_days = models.PositiveIntegerField(default=30)


class RentalOrder(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACTIVE = "active", "Active"
        RETURNED = "returned", "Returned"
        CANCELLED = "cancelled", "Cancelled"
        DISPUTED = "disputed", "Disputed"

    listing = models.ForeignKey(
        RentalListing, on_delete=models.CASCADE, related_name="orders"
    )
    renter = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="rentals"
    )
    start_date = models.DateField()
    end_date = models.DateField()
    total = models.DecimalField(max_digits=14, decimal_places=2)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )


class RentalAvailability(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        BLOCKED = "blocked", "Blocked"
        BOOKED = "booked", "Booked"

    listing = models.ForeignKey(
        RentalListing, on_delete=models.CASCADE, related_name="availability"
    )
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices)


class RentalReturn(TimeStampedUUIDModel):
    rental_order = models.OneToOneField(
        RentalOrder, on_delete=models.CASCADE, related_name="return_record"
    )
    returned_at = models.DateTimeField()
    condition = models.CharField(max_length=50)
    notes = models.TextField(blank=True, default="")
