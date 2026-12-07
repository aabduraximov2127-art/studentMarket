from django.urls import path

from . import views

urlpatterns = [
    path("", views.MeView.as_view(), name="me"),
    path("settings/", views.MeSettingsView.as_view(), name="me-settings"),
]
