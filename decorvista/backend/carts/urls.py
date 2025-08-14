from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CartViewSet, CartItemViewSet

router = DefaultRouter()
router.register(r'items', CartItemViewSet, basename='cart-item')

cart_list = CartViewSet.as_view({'get': 'list'})

urlpatterns = [
    path('', cart_list, name='cart'),
    path('add-item/', CartViewSet.as_view({'post': 'add_item'}), name='cart-add-item'),
    path('remove-item/', CartViewSet.as_view({'post': 'remove_item'}), name='cart-remove-item'),
    path('update-quantity/', CartViewSet.as_view({'post': 'update_quantity'}), name='cart-update-quantity'),
    path('', include(router.urls)),
]