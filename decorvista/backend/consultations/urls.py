from rest_framework.routers import DefaultRouter
from .views import AvailabilitySlotViewSet, ConsultationViewSet

router = DefaultRouter()
router.register(r'availability', AvailabilitySlotViewSet, basename='availability')
router.register(r'', ConsultationViewSet, basename='consultation')

urlpatterns = router.urls