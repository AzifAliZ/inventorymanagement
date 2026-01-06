from rest_framework import viewsets, filters
from .models import RepairTicket
from .serializers import RepairTicketSerializer
from django_filters.rest_framework import DjangoFilterBackend

class TicketViewSet(viewsets.ModelViewSet):
    queryset = RepairTicket.objects.all()
    serializer_class = RepairTicketSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'technician']

    def perform_create(self, serializer):
        # Auto-set status to 'open' if not provided (though defaults in model handle this)
        serializer.save()
