from rest_framework import serializers
from .models import ClothingItem, Outfit


class ClothingItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClothingItem
        fields = "__all__"
        read_only_fields = ("processed_image", "wear_count", "created_at")


class OutfitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Outfit
        fields = "__all__"
        read_only_fields = ("created_at",)
