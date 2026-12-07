"""In-app / Telegram notifications."""
from django.conf import settings
from django.db import models

from core.models import TimeStampedUUIDModel


class Notification(TimeStampedUUIDModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
    )
    type = models.CharField(max_length=64, db_index=True)
    payload = models.JSONField(default=dict)
    read_at = models.DateTimeField(null=True, blank=True)


class NotificationSettings(TimeStampedUUIDModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notification_settings",
    )
    web_enabled = models.BooleanField(default=True)
    telegram_enabled = models.BooleanField(default=True)
    event_preferences = models.JSONField(default=dict, blank=True)
