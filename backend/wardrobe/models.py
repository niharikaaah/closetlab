from django.db import models
from django.core.files.base import ContentFile
import os

class ClothingItem(models.Model):
    CATEGORY_CHOICES = [
        ('top', 'Top'),
        ('bottom', 'Bottom'),
        ('shoes', 'Shoes'),
        ('outerwear', 'Outerwear'),
        ('accessory', 'Accessory'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='top')
    original_image = models.ImageField(upload_to='clothing/original/')
    processed_image = models.ImageField(upload_to='clothing/processed/', blank=True, null=True)
    wear_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Trigger background removal and vector styling on upload
        if self.original_image and not self.processed_image:
            from .processors import process_clothing_image
            
            image_bytes = self.original_image.read()
            processed_bytes = process_clothing_image(image_bytes)
            
            filename = os.path.basename(self.original_image.name)
            name, _ = os.path.splitext(filename)
            processed_filename = f"{name}_processed.png"
            
            self.processed_image.save(processed_filename, ContentFile(processed_bytes), save=False)
            
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.category} ({self.id})"

from django.db import models

class ClothingItem(models.Model):
    CATEGORY_CHOICES = [
        ('top', 'Top'),
        ('bottom', 'Bottom'),
        ('shoes', 'Shoes'),
        ('outerwear', 'Outerwear'),
    ]
    original_image = models.ImageField(upload_to='clothing/original/')
    processed_image = models.ImageField(upload_to='clothing/processed/', blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    wear_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} ({self.id})"

# --- NEW OUTFIT MODEL ---
class Outfit(models.Model):
    name = models.CharField(max_length=100, default="My Styled Outfit")
    # Stores JSON array of items on canvas with positions: [{id, top, left, zIndex}]
    layout_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name