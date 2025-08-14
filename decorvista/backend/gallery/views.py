from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Tag, Inspiration, FavoriteInspiration
from .serializers import TagSerializer, InspirationSerializer, FavoriteInspirationSerializer


# Create your views here.


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAdminUser]


class InspirationViewSet(viewsets.ModelViewSet):
    queryset = Inspiration.objects.all().order_by('-created_at')
    serializer_class = InspirationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields = ['room_type', 'theme', 'color_scheme', 'tags__id']
    search_fields = ['title', 'theme', 'color_scheme']
    ordering_fields = ['created_at', 'title']

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def favorite(self, request, pk=None):
        inspiration = self.get_object()
        FavoriteInspiration.objects.get_or_create(user=request.user, inspiration=inspiration)
        return Response({'detail': 'Added to favorites'})

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def unfavorite(self, request, pk=None):
        inspiration = self.get_object()
        FavoriteInspiration.objects.filter(user=request.user, inspiration=inspiration).delete()
        return Response({'detail': 'Removed from favorites'})

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_favorites(self, request):
        favorites = FavoriteInspiration.objects.filter(user=request.user).select_related('inspiration')
        inspirations = [f.inspiration for f in favorites]
        return Response(self.get_serializer(inspirations, many=True).data)
