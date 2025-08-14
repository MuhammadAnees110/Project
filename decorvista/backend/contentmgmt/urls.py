from rest_framework.routers import DefaultRouter
from .views import PageViewSet, AnnouncementViewSet

router = DefaultRouter()
router.register(r'pages', PageViewSet, basename='page')
router.register(r'announcements', AnnouncementViewSet, basename='announcement')

urlpatterns = router.urls