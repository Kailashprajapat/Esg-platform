from django.contrib import admin

# Register your models here.
from.models import SourceUpload,EmissionRecord
admin.site.register(SourceUpload)
admin.site.register(EmissionRecord)
