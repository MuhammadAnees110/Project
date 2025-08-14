from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegistrationView, ProfileViewSet, InteriorDesignerViewSet, DesignViewSet

router = DefaultRouter()
router.register(r'profiles', ProfileViewSet, basename='profile')
router.register(r'designers', InteriorDesignerViewSet, basename='designer')
router.register(r'designs', DesignViewSet, basename='design')

urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('', include(router.urls)),
]