from rest_framework import viewsets
from .models import ClothingItem, Outfit
from .serializers import ClothingItemSerializer, OutfitSerializer
from .processors import process_clothing_image

class ClothingItemViewSet(viewsets.ModelViewSet):
    queryset = ClothingItem.objects.all().order_by('-created_at')
    serializer_class = ClothingItemSerializer

    def perform_create(self, serializer):
        instance = serializer.save()
        if instance.original_image:
            in_path = instance.original_image.path
            out_filename = f"processed_{instance.id}.png"
            out_path = f"media/clothing/processed/{out_filename}"
            
            # Process image via ONNX + Line-Art filter
            process_clothing_image(in_path, out_path)
            instance.processed_image = f"clothing/processed/{out_filename}"
            instance.save()

class OutfitViewSet(viewsets.ModelViewSet):
    queryset = Outfit.objects.all().order_by('-created_at')
    serializer_class = OutfitSerializer