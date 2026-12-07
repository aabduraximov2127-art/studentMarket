"""Reports, restrictions, audit, prohibited items."""
from django.conf import settings
from django.db import models

from core.models import TimeStampedUUIDModel


class Report(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        RESOLVED = "resolved", "Resolved"
        REJECTED = "rejected", "Rejected"

    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reports"
    )
    target_type = models.CharField(max_length=50)
    target_id = models.UUIDField()
    reason = models.TextField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.OPEN, db_index=True
    )


class ModerationAction(TimeStampedUUIDModel):
    report = models.ForeignKey(
        Report, on_delete=models.CASCADE, related_name="actions"
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="moderation_actions",
    )
    action = models.CharField(max_length=64)
    reason = models.TextField(blank=True, default="")


class UserRestriction(TimeStampedUUIDModel):
    class Type(models.TextChoices):
        TRADE_BLOCK = "trade_block", "Trade block"
        CHAT_BLOCK = "chat_block", "Chat block"
        FULL_BAN = "full_ban", "Full ban"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="restrictions",
    )
    type = models.CharField(max_length=30, choices=Type.choices)
    reason = models.TextField()
    expires_at = models.DateTimeField(null=True, blank=True)


class AuditLog(TimeStampedUUIDModel):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )
    action = models.CharField(max_length=100)
    target_type = models.CharField(max_length=50)
    target_id = models.UUIDField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)


class ProhibitedItem(TimeStampedUUIDModel):
    category = models.ForeignKey(
        "products.Category",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="prohibited_rules",
    )
    rule = models.TextField()
    is_active = models.BooleanField(default=True)
