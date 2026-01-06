from rest_framework import viewsets, filters
from .models import InventoryItem
from .serializers import InventoryItemSerializer

class InventoryViewSet(viewsets.ModelViewSet):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['item_type']
    ordering_fields = ['quantity', 'threshold']
