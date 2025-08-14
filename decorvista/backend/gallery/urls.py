from rest_framework.routers import DefaultRouter
from .views import TagViewSet, InspirationViewSet

router = DefaultRouter()
router.register(r'tags', TagViewSet, basename='tag')
router.register(r'inspirations', InspirationViewSet, basename='inspiration')

urlpatterns = router.urls