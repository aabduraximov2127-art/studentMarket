"""Products / catalog domain."""
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

from core.models import TimeStampedUUIDModel


class Category(TimeStampedUUIDModel):
    name_uz = models.CharField(max_length=120)
    name_ru = models.CharField(max_length=120)
    name_en = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name_uz


class SubCategory(TimeStampedUUIDModel):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="subcategories"
    )
    name_uz = models.CharField(max_length=120)
    name_ru = models.CharField(max_length=120)
    name_en = models.CharField(max_length=120)
    slug = models.SlugField()
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["category", "slug"], name="unique_subcategory_slug"
            )
        ]


class Tag(TimeStampedUUIDModel):
    name = models.CharField(max_length=64, unique=True)
    slug = models.SlugField(unique=True)


class Product(TimeStampedUUIDModel):
    class Condition(models.TextChoices):
        NEW = "new", "New"
        LIKE_NEW = "like_new", "Like new"
        GOOD = "good", "Good"
        FAIR = "fair", "Fair"
        POOR = "poor", "Poor"

    class ListingType(models.TextChoices):
        SALE = "sale", "Sale"
        EXCHANGE = "exchange", "Exchange"
        RENTAL = "rental", "Rental"
        FREE = "free", "Free"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PENDING = "pending", "Pending"
        ACTIVE = "active", "Active"
        REJECTED = "rejected", "Rejected"
        RESERVED = "reserved", "Reserved"
        SOLD = "sold", "Sold"
        ARCHIVED = "archived", "Archived"

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="products"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="products"
    )
    subcategory = models.ForeignKey(
        SubCategory,
        on_delete=models.PROTECT,
        related_name="products",
        null=True,
        blank=True,
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220)
    description = models.TextField()
    price = models.DecimalField(
        max_digits=14, decimal_places=2, validators=[MinValueValidator(0)]
    )
    condition = models.CharField(max_length=20, choices=Condition.choices)
    listing_type = models.CharField(max_length=20, choices=ListingType.choices)
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(0)])
    region = models.CharField(max_length=100)
    is_negotiable = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.DRAFT, db_index=True
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name="products")

    class Meta:
        indexes = [
            models.Index(fields=["status", "category", "price"]),
            models.Index(fields=["listing_type", "status"]),
            models.Index(fields=["region"]),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0), name="product_price_non_negative"
            ),
        ]


class ProductImage(TimeStampedUUIDModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/")
    position = models.PositiveSmallIntegerField(default=0)


class ProductAttribute(TimeStampedUUIDModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="attributes"
    )
    key = models.CharField(max_length=64)
    value = models.CharField(max_length=255)


class ProductView(TimeStampedUUIDModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="views"
    )
    viewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="product_views",
    )
    viewed_at = models.DateTimeField(auto_now_add=True)


class ProductPriceHistory(TimeStampedUUIDModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="price_history"
    )
    old_price = models.DecimalField(max_digits=14, decimal_places=2)
    new_price = models.DecimalField(max_digits=14, decimal_places=2)


class Favorite(TimeStampedUUIDModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites"
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="favorited_by"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"], name="unique_favorite"
            )
        ]


class RecentlyViewed(TimeStampedUUIDModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="recently_viewed",
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="recent_viewers"
    )
    last_viewed_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"], name="unique_recently_viewed"
            )
        ]
