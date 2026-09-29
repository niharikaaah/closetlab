from django.contrib import admin
from .models import ClothingItem

@admin.register(ClothingItem)
class ClothingItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'category', 'wear_count', 'created_at')
    list_filter = ('category',)
    search_fields = ('category',)