"""Role and ownership helpers (object-level checks)."""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminRole(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and getattr(user, "role", None) == "admin")


class IsSellerRole(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and getattr(user, "role", None) in ("seller", "admin")
        )


class IsOwnerOrReadOnly(BasePermission):
    owner_field = "seller"

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        owner = getattr(obj, self.owner_field, None)
        return owner == request.user or getattr(request.user, "role", None) == "admin"


class IsNotBlocked(BasePermission):
    message = "Account is restricted."

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return True
        return not getattr(user, "is_trade_blocked", False)
