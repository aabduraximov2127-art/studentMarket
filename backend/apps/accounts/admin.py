from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import (
    BlockedUser,
    RoleChangeHistory,
    SellerApplication,
    SellerProfile,
    User,
    UserProfile,
    UserSession,
    UserSettings,
    UserVerification,
)


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ("username", "email", "role", "is_active", "birth_date")
    list_filter = ("role", "is_active")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("-date_joined",)
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("StudentMarket", {"fields": ("birth_date", "role")}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        (None, {"fields": ("email", "birth_date", "first_name", "last_name")}),
    )


admin.site.register(UserProfile)
admin.site.register(UserSettings)
admin.site.register(UserVerification)
admin.site.register(UserSession)
admin.site.register(BlockedUser)
admin.site.register(SellerApplication)
admin.site.register(SellerProfile)
admin.site.register(RoleChangeHistory)
