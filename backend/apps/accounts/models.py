"""Accounts domain — User, profile, verification, seller, sessions."""
import uuid

from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from core.models import TimeStampedUUIDModel


class User(AbstractUser):
    class Role(models.TextChoices):
        CLIENT = "client", "Client"
        SELLER = "seller", "Seller"
        ADMIN = "admin", "Admin"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    birth_date = models.DateField()
    role = models.CharField(
        max_length=20, choices=Role.choices, default=Role.CLIENT, db_index=True
    )
    is_active = models.BooleanField(default=False)  # pending until Telegram verify
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    REQUIRED_FIELDS = ["email", "birth_date", "first_name", "last_name"]

    class Meta:
        indexes = [
            models.Index(fields=["email"]),
            models.Index(fields=["username"]),
            models.Index(fields=["role"]),
        ]

    def clean(self):
        super().clean()
        if self.birth_date:
            today = timezone.now().date()
            if self.birth_date > today:
                raise ValidationError({"birth_date": "Future date is not allowed."})
            age = (
                today.year
                - self.birth_date.year
                - (
                    (today.month, today.day)
                    < (self.birth_date.month, self.birth_date.day)
                )
            )
            if age < 16:
                raise ValidationError({"birth_date": "Minimum age is 16."})

    @property
    def age(self) -> int:
        today = timezone.now().date()
        return (
            today.year
            - self.birth_date.year
            - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        )

    @property
    def is_minor(self) -> bool:
        return self.age < 18

    @property
    def is_trade_blocked(self) -> bool:
        qs = getattr(self, "restrictions", None)
        if qs is None:
            return False
        return qs.filter(
            models.Q(expires_at__isnull=True) | models.Q(expires_at__gt=timezone.now())
        ).exists()


class UserProfile(TimeStampedUUIDModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    bio = models.TextField(blank=True, default="")
    region = models.CharField(max_length=100, blank=True, default="")


class UserSettings(TimeStampedUUIDModel):
    class Language(models.TextChoices):
        UZ = "uz", "O‘zbek"
        RU = "ru", "Русский"
        EN = "en", "English"

    class Theme(models.TextChoices):
        LIGHT = "light", "Light"
        DARK = "dark", "Dark"
        SYSTEM = "system", "System"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="settings")
    language = models.CharField(
        max_length=5, choices=Language.choices, default=Language.UZ
    )
    theme = models.CharField(
        max_length=10, choices=Theme.choices, default=Theme.SYSTEM
    )
    privacy = models.JSONField(default=dict, blank=True)


class UserVerification(TimeStampedUUIDModel):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="verifications"
    )
    telegram_id = models.BigIntegerField(null=True, blank=True, unique=True)
    token_hash = models.CharField(max_length=128, db_index=True)
    expires_at = models.DateTimeField()
    verified_at = models.DateTimeField(null=True, blank=True)
    attempts = models.PositiveSmallIntegerField(default=0)
    consent_metadata = models.JSONField(default=dict, blank=True)
    is_consumed = models.BooleanField(default=False)

    class Meta:
        indexes = [models.Index(fields=["token_hash", "expires_at"])]


class UserSession(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sessions")
    refresh_jti = models.CharField(max_length=64, unique=True)
    expires_at = models.DateTimeField()
    revoked_at = models.DateTimeField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True, default="")
    ip_address = models.GenericIPAddressField(null=True, blank=True)


class BlockedUser(TimeStampedUUIDModel):
    blocker = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="blocking"
    )
    blocked = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="blocked_by"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["blocker", "blocked"], name="unique_block_pair"
            )
        ]


class SellerApplication(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="seller_applications"
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True
    )
    reason = models.TextField(blank=True, default="")
    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_seller_applications",
    )
    review_note = models.TextField(blank=True, default="")


class SellerProfile(TimeStampedUUIDModel):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="seller_profile"
    )
    display_name = models.CharField(max_length=120)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)


class RoleChangeHistory(TimeStampedUUIDModel):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="role_history"
    )
    old_role = models.CharField(max_length=20)
    new_role = models.CharField(max_length=20)
    actor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="role_changes_made",
    )
    reason = models.TextField(blank=True, default="")
