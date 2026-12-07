from django.urls import path

from . import views

urlpatterns = [
    path(
        "telegram/verify/",
        views.InternalTelegramVerifyView.as_view(),
        name="internal-telegram-verify",
    ),
]
