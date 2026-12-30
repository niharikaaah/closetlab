from django.core.files.base import ContentFile
from rest_framework import viewsets
from .models import ClothingItem, Outfit
from .serializers import ClothingItemSerializer, OutfitSerializer
from .processors import process_clothing_image


class ClothingItemViewSet(viewsets.ModelViewSet):
    queryset = ClothingItem.objects.all()
    serializer_class = ClothingItemSerializer

    def perform_create(self, serializer):
        item = serializer.save()
        if item.original_image:
            processed = process_clothing_image(item.original_image.read())
            filename = f"closetlab_item_{item.pk}.png"
            item.processed_image.save(filename, ContentFile(processed), save=True)


class OutfitViewSet(viewsets.ModelViewSet):
    queryset = Outfit.objects.all()
    serializer_class = OutfitSerializer
