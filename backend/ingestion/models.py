from django.db import models

# Create your models here.
from tenants.models import Tenant
class SourceUpload(models.Model):
    SOURCE_TYPES = [
        ("sap" , "Sap"),
        ("utility", "Utility"),
        ("travel", "Travel"),
    ]
    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE
    )

    Source_type = models.CharField(
      max_length=20,
      choices=SOURCE_TYPES
)

    file = models.FileField(
        upload_to="uploads/"
)

    uploaded_at = models.DateTimeField(
        auto_now_add=True
)
class EmissionRecord(models.Model):
    STATUS_CHOICES =[
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("flagged", "Flagged"),
    ]
    Tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE
    )
    Source_Upload = models.ForeignKey(
    SourceUpload,
    on_delete=models.CASCADE
)
    category = models.CharField(max_length=100)

    scope = models.CharField(max_length=50)
 
    raw_data = models.JSONField()

    normalized_value = models.FloatField()

    normalized_unit = models.CharField(max_length=50)

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
 