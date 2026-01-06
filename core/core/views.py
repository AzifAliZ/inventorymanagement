from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import models
from assets.models import Asset
from inventory.models import InventoryItem
from tickets.models import RepairTicket

class DashboardAnalyticsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_assets = Asset.objects.count()
        total_inventory = InventoryItem.objects.count()
        low_stock_items = InventoryItem.objects.filter(quantity__lte=models.F('threshold')).count()
        open_tickets = RepairTicket.objects.filter(status='open').count()
        
        # Simple chart data: Assets by status
        asset_status_counts = {
            'available': Asset.objects.filter(status='available').count(),
            'assigned': Asset.objects.filter(status='assigned').count(),
            'repair': Asset.objects.filter(status='repair').count(),
        }

        return Response({
            'counts': {
                'total_assets': total_assets,
                'total_inventory': total_inventory,
                'low_stock_items': low_stock_items,
                'open_tickets': open_tickets,
            },
            'charts': {
                'asset_status': asset_status_counts
            }
        })
