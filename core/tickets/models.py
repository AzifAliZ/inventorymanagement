from django.db import models
from assets.models import Asset
from users.models import User

class RepairTicket(models.Model):
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('closed', 'Closed'),
    )

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE)
    issue = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    technician = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
