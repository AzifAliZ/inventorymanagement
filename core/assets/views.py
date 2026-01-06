from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.utils import timezone
from .models import Asset, Assignment
from .serializers import AssetSerializer, AssignmentSerializer
from django_filters.rest_framework import DjangoFilterBackend

class AssetViewSet(viewsets.ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    filter_backends = [filters.SearchFilter, DjangoFilterBackend, filters.OrderingFilter]
    search_fields = ['name', 'serial_number']
    filterset_fields = ['status', 'asset_type']

    @action(detail=True, methods=['post'])
    def assign(self, request, pk=None):
        asset = self.get_object()
        user_id = request.data.get('user_id')
        if not user_id:
            return Response({'error': 'User ID required'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Close previous assignment if exists
        previous_assignment = Assignment.objects.filter(asset=asset, date_returned__isnull=True).first()
        if previous_assignment:
            previous_assignment.date_returned = timezone.now().date()
            previous_assignment.save()

        Assignment.objects.create(
            asset=asset,
            employee_id=user_id,
            date_assigned=timezone.now().date()
        )
        asset.status = 'assigned'
        asset.save()
        return Response({'status': 'assigned'})

    @action(detail=True, methods=['post'])
    def return_asset(self, request, pk=None):
        asset = self.get_object()
        assignment = Assignment.objects.filter(asset=asset, date_returned__isnull=True).first()
        if assignment:
            assignment.date_returned = timezone.now().date()
            assignment.save()
            asset.status = 'available'
            asset.save()
            return Response({'status': 'returned'})
        return Response({'error': 'Asset not assigned'}, status=status.HTTP_400_BAD_REQUEST)

class AssignmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
