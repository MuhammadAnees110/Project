from rest_framework.routers import DefaultRouter
from .views import BlogTagViewSet, PostViewSet

router = DefaultRouter()
router.register(r'tags', BlogTagViewSet, basename='blog-tag')
router.register(r'posts', PostViewSet, basename='post')

urlpatterns = router.urls