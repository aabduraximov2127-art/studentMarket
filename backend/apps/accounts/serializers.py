from datetime import date

from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import SellerApplication, User, UserProfile, UserSettings


def calc_age(birth_date: date) -> int:
    today = date.today()
    return (
        today.year
        - birth_date.year
        - ((today.month, today.day) < (birth_date.month, birth_date.day))
    )


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)
    accept_terms = serializers.BooleanField(write_only=True)

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "first_name",
            "last_name",
            "birth_date",
            "password",
            "password_confirm",
            "accept_terms",
        )

    def validate_birth_date(self, value):
        if value > date.today():
            raise serializers.ValidationError("Future date is not allowed.")
        if calc_age(value) < 16:
            raise serializers.ValidationError("Minimum age is 16.")
        return value

    def validate(self, attrs):
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError(
                {"password_confirm": "Passwords do not match."}
            )
        if not attrs.get("accept_terms"):
            raise serializers.ValidationError(
                {"accept_terms": "You must accept terms and privacy policy."}
            )
        validate_password(attrs["password"])
        return attrs

    def create(self, validated_data):
        validated_data.pop("password_confirm")
        validated_data.pop("accept_terms")
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.role = User.Role.CLIENT
        user.is_active = False
        user.save()
        UserProfile.objects.create(user=user)
        UserSettings.objects.create(user=user)
        return user


class LoginSerializer(serializers.Serializer):
    login = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        login = attrs["login"]
        password = attrs["password"]
        try:
            user = User.objects.get(username__iexact=login)
        except User.DoesNotExist:
            try:
                user = User.objects.get(email__iexact=login)
            except User.DoesNotExist:
                raise serializers.ValidationError("Invalid credentials.")
        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials.")
        if not user.is_active:
            raise serializers.ValidationError("Account is not verified yet.")
        attrs["user"] = user
        return attrs


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "role",
            "is_active",
            "date_joined",
        )
        read_only_fields = fields


class MeSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()
    settings = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "role",
            "profile",
            "settings",
        )
        read_only_fields = ("id", "username", "email", "role")

    def get_profile(self, obj):
        p = getattr(obj, "profile", None)
        if not p:
            return None
        return {"bio": p.bio, "region": p.region, "avatar": p.avatar.url if p.avatar else None}

    def get_settings(self, obj):
        s = getattr(obj, "settings", None)
        if not s:
            return None
        return {"language": s.language, "theme": s.theme, "privacy": s.privacy}


class UserSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserSettings
        fields = ("language", "theme", "privacy")


class SellerApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellerApplication
        fields = ("id", "status", "reason", "created_at")
        read_only_fields = ("id", "status", "created_at")
