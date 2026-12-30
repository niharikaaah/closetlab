from rest_framework.routers import DefaultRouter
from .views import ClothingItemViewSet, OutfitViewSet

router = DefaultRouter()
router.register("clothing", ClothingItemViewSet, basename="clothing")
router.register("outfits", OutfitViewSet, basename="outfit")

urlpatterns = router.urls
