from django.db import models


class ClothingItem(models.Model):
    CATEGORY_CHOICES = [
        ("top", "Top"),
        ("bottom", "Bottom"),
        ("shoes", "Shoes"),
        ("outerwear", "Outerwear"),
        ("accessory", "Accessory"),
        ("one_piece", "One piece"),
    ]

    name = models.CharField(max_length=100, default="New clothing item")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="top")
    original_image = models.ImageField(upload_to="clothing/original/")
    processed_image = models.ImageField(upload_to="clothing/illustrated/", blank=True, null=True)
    wear_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.category})"


class Outfit(models.Model):
    name = models.CharField(max_length=100, default="Untitled outfit")
    # Stores garment IDs, canvas positions, dimensions, rotations and layer order.
    layout_data = models.JSONField(default=list, blank=True)
    avatar_data = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
