from django.urls import path

from . import views

urlpatterns = [
    path(
        "applications/",
        views.SellerApplicationCreateView.as_view(),
        name="seller-applications",
    ),
]
