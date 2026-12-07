"""Auth / profile / seller / internal Telegram verify (Foundation skeleton)."""
import hashlib
import secrets
from datetime import timedelta

from django.conf import settings
from django.db import transaction
from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import SellerApplication, User, UserSettings, UserVerification
from .serializers import (
    LoginSerializer,
    MeSerializer,
    RegisterSerializer,
    SellerApplicationSerializer,
    UserSettingsSerializer,
)


def _hash_token(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class RegisterView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        raw = secrets.token_urlsafe(32)
        UserVerification.objects.create(
            user=user,
            token_hash=_hash_token(raw),
            expires_at=timezone.now()
            + timedelta(minutes=settings.VERIFICATION_TOKEN_TTL_MINUTES),
            consent_metadata={"terms_accepted": True},
        )
        bot = settings.TELEGRAM_BOT_USERNAME or "StudentMarketBot"
        deep_link = f"https://t.me/{bot}?start={raw}"
        return Response(
            {
                "user_id": str(user.id),
                "status": "pending",
                "telegram_deep_link": deep_link,
                "expires_in_minutes": settings.VERIFICATION_TOKEN_TTL_MINUTES,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": MeSerializer(user).data,
            }
        )


class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        refresh = request.data.get("refresh")
        if refresh:
            try:
                token = RefreshToken(refresh)
                token.blacklist()
            except Exception:
                pass
        return Response({"detail": "Logged out."})


class TelegramStartView(APIView):
    """Issue a fresh deep-link token for an existing pending user session."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        user_id = request.data.get("user_id")
        try:
            user = User.objects.get(id=user_id, is_active=False)
        except User.DoesNotExist:
            return Response(
                {"code": "not_found", "message": "Pending user not found.", "field_errors": {}},
                status=status.HTTP_404_NOT_FOUND,
            )
        raw = secrets.token_urlsafe(32)
        UserVerification.objects.create(
            user=user,
            token_hash=_hash_token(raw),
            expires_at=timezone.now()
            + timedelta(minutes=settings.VERIFICATION_TOKEN_TTL_MINUTES),
        )
        bot = settings.TELEGRAM_BOT_USERNAME or "StudentMarketBot"
        return Response(
            {
                "telegram_deep_link": f"https://t.me/{bot}?start={raw}",
                "expires_in_minutes": settings.VERIFICATION_TOKEN_TTL_MINUTES,
            }
        )


class TelegramConfirmView(APIView):
    """Web polls / confirms that Telegram linking finished."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        user_id = request.data.get("user_id")
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {"code": "not_found", "message": "User not found.", "field_errors": {}},
                status=status.HTTP_404_NOT_FOUND,
            )
        verified = user.verifications.filter(
            verified_at__isnull=False, telegram_id__isnull=False
        ).exists()
        return Response(
            {
                "verified": verified,
                "is_active": user.is_active,
            }
        )


class VerificationStatusView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        user_id = request.query_params.get("user_id")
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {"code": "not_found", "message": "User not found.", "field_errors": {}},
                status=status.HTTP_404_NOT_FOUND,
            )
        latest = user.verifications.order_by("-created_at").first()
        return Response(
            {
                "is_active": user.is_active,
                "has_telegram": bool(
                    latest and latest.telegram_id and latest.verified_at
                ),
                "expires_at": latest.expires_at if latest else None,
            }
        )


class InternalTelegramVerifyView(APIView):
    """Bot-only: consume one-time token and bind telegram_id atomically."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        service = request.headers.get("X-Internal-Token", "")
        if not settings.INTERNAL_API_TOKEN or service != settings.INTERNAL_API_TOKEN:
            return Response(
                {"code": "forbidden", "message": "Invalid service token.", "field_errors": {}},
                status=status.HTTP_403_FORBIDDEN,
            )
        raw_token = request.data.get("token")
        telegram_id = request.data.get("telegram_id")
        if not raw_token or not telegram_id:
            return Response(
                {
                    "code": "validation_error",
                    "message": "token and telegram_id required",
                    "field_errors": {},
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        token_hash = _hash_token(raw_token)
        with transaction.atomic():
            verification = (
                UserVerification.objects.select_for_update()
                .filter(token_hash=token_hash, is_consumed=False)
                .first()
            )
            if not verification:
                return Response(
                    {
                        "code": "invalid_token",
                        "message": "Token invalid or reused.",
                        "field_errors": {},
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if verification.expires_at < timezone.now():
                return Response(
                    {
                        "code": "expired_token",
                        "message": "Token expired.",
                        "field_errors": {},
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if (
                UserVerification.objects.filter(telegram_id=telegram_id)
                .exclude(id=verification.id)
                .exists()
            ):
                return Response(
                    {
                        "code": "conflict",
                        "message": "Telegram ID already linked.",
                        "field_errors": {},
                    },
                    status=status.HTTP_409_CONFLICT,
                )
            verification.attempts += 1
            if verification.attempts > 5:
                verification.save(update_fields=["attempts"])
                return Response(
                    {
                        "code": "rate_limited",
                        "message": "Too many attempts.",
                        "field_errors": {},
                    },
                    status=status.HTTP_429_TOO_MANY_REQUESTS,
                )
            verification.telegram_id = telegram_id
            verification.verified_at = timezone.now()
            verification.is_consumed = True
            verification.save()
            user = verification.user
            user.is_active = True
            user.save(update_fields=["is_active", "updated_at"])
        return Response({"ok": True, "user_id": str(user.id)})


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = MeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class MeSettingsView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        settings_obj, _ = UserSettings.objects.get_or_create(user=self.request.user)
        return settings_obj


class SellerApplicationCreateView(generics.CreateAPIView):
    serializer_class = SellerApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, status=SellerApplication.Status.PENDING)
