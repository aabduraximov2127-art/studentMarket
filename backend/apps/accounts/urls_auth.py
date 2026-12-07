from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="auth-register"),
    path("login/", views.LoginView.as_view(), name="auth-login"),
    path("refresh/", TokenRefreshView.as_view(), name="auth-refresh"),
    path("logout/", views.LogoutView.as_view(), name="auth-logout"),
    path("telegram/start/", views.TelegramStartView.as_view(), name="auth-tg-start"),
    path(
        "telegram/confirm/",
        views.TelegramConfirmView.as_view(),
        name="auth-tg-confirm",
    ),
    path(
        "verification/status/",
        views.VerificationStatusView.as_view(),
        name="auth-verification-status",
    ),
]
