"""API v1 route map (skeleton — views wired as apps grow)."""
from django.urls import include, path

urlpatterns = [
    path("auth/", include("apps.accounts.urls_auth")),
    path("me/", include("apps.accounts.urls_me")),
    path("seller/", include("apps.accounts.urls_seller")),
    path("categories/", include("apps.products.urls_categories")),
    path("products/", include("apps.products.urls_products")),
    path("favorites/", include("apps.products.urls_favorites")),
    path("cart/", include("apps.orders.urls_cart")),
    path("orders/", include("apps.orders.urls_orders")),
    path("exchange/", include("apps.exchange.urls")),
    path("offers/", include("apps.offers.urls_offers")),
    path("wanted/", include("apps.offers.urls_wanted")),
    path("rentals/", include("apps.rental.urls")),
    path("conversations/", include("apps.chat.urls")),
    path("reviews/", include("apps.reviews.urls")),
    path("reports/", include("apps.moderation.urls_reports")),
    path("notifications/", include("apps.notifications.urls")),
    path("payments/", include("apps.payments.urls")),
    path("admin/", include("apps.moderation.urls_admin")),
    path("internal/", include("apps.accounts.urls_internal")),
]
