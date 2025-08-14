from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import AvailabilitySlot, Consultation
from .serializers import AvailabilitySlotSerializer, ConsultationSerializer
from accounts.models import InteriorDesigner


class AvailabilitySlotViewSet(viewsets.ModelViewSet):
    serializer_class = AvailabilitySlotSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if hasattr(self.request.user, 'designer_profile'):
            return AvailabilitySlot.objects.filter(designer=self.request.user.designer_profile)
        return AvailabilitySlot.objects.none()

    def perform_create(self, serializer):
        serializer.save(designer=self.request.user.designer_profile)


class ConsultationViewSet(viewsets.ModelViewSet):
    serializer_class = ConsultationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['status', 'designer__id']
    ordering_fields = ['scheduled_datetime', 'created_at']

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'designer_profile'):
            return Consultation.objects.filter(designer=user.designer_profile)
        return Consultation.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        consultation = self.get_object()
        if hasattr(request.user, 'designer_profile') and consultation.designer == request.user.designer_profile:
            consultation.status = Consultation.Status.CANCELED
            consultation.save()
            return Response(ConsultationSerializer(consultation).data)
        if consultation.user == request.user:
            consultation.status = Consultation.Status.CANCELED
            consultation.save()
            return Response(ConsultationSerializer(consultation).data)
        return Response({'detail': 'Not permitted'}, status=status.HTTP_403_FORBIDDEN)

    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        consultation = self.get_object()
        if hasattr(request.user, 'designer_profile') and consultation.designer == request.user.designer_profile:
            consultation.status = Consultation.Status.CONFIRMED
            consultation.save()
            return Response(ConsultationSerializer(consultation).data)
        return Response({'detail': 'Only designer can confirm'}, status=status.HTTP_403_FORBIDDEN)
