from rest_framework.decorators import api_view
from rest_framework.response import Response

from tenants.models import Tenant
from .models import SourceUpload, EmissionRecord
from .serializers import EmissionRecordSerializer

from .parsers.sap_parser import parse_sap_csv
from .parsers.utility_parser import parse_utility_csv
from .parsers.travel_parser import parse_travel_csv

from .services.normalization_service import normalize_unit


@api_view(["POST"])
def upload_data(request):

    file = request.FILES["file"]
    source_type = request.data["source_type"]

    tenant = Tenant.objects.first()

    upload = SourceUpload.objects.create(
        tenant=tenant,
        source_type=source_type,
        file=file
    )

    file_path = upload.file.path

    records = []

    if source_type == "sap":
        records = parse_sap_csv(file_path)

    elif source_type == "utility":
        records = parse_utility_csv(file_path)

    elif source_type == "travel":
        records = parse_travel_csv(file_path)

    for item in records:

        value = item.get("quantity", 0)
        unit = item.get("unit", "unknown")

        normalized_value = normalize_unit(value, unit)

        EmissionRecord.objects.create(
            tenant=tenant,
            source_upload=upload,
            category=item.get("category", "unknown"),
            scope="scope_3",
            raw_data=item,
            normalized_value=normalized_value
        )

    return Response({
        "message": "Upload Successful"
    })


@api_view(["GET"])
def get_records(request):

    records = EmissionRecord.objects.all()

    serializer = EmissionRecordSerializer(
        records,
        many=True
    )

    return Response(serializer.data)


@api_view(["POST"])
def approve_record(request, pk):

    record = EmissionRecord.objects.get(id=pk)

    record.status = "approved"
    record.save()

    return Response({
        "message": "Approved"
    })
from rest_framework.decorators import api_view
from rest_framework.response import Response

from tenants.models import Tenant
from .models import SourceUpload, EmissionRecord
from .serializers import EmissionRecordSerializer

from .parsers.sap_parser import parse_sap_csv
from .parsers.utility_parser import parse_utility_csv
from .parsers.travel_parser import parse_travel_csv

from .services.normalization_service import normalize_unit


@api_view(["POST"])
def upload_data(request):

    file = request.FILES["file"]
    source_type = request.data["source_type"]

    tenant = Tenant.objects.first()

    upload = SourceUpload.objects.create(
        tenant=tenant,
        source_type=source_type,
        file=file
    )

    file_path = upload.file.path

    records = []

    if source_type == "sap":
        records = parse_sap_csv(file_path)

    elif source_type == "utility":
        records = parse_utility_csv(file_path)

    elif source_type == "travel":
        records = parse_travel_csv(file_path)

    for item in records:

        value = item.get("quantity", 0)
        unit = item.get("unit", "unknown")

        normalized_value = normalize_unit(value, unit)

        EmissionRecord.objects.create(
            tenant=tenant,
            source_upload=upload,
            category=item.get("category", "unknown"),
            scope="scope_3",
            raw_data=item,
            normalized_value=normalized_value
        )

    return Response({
        "message": "Upload Successful"
    })


@api_view(["GET"])
def get_records(request):

    records = EmissionRecord.objects.all()

    serializer = EmissionRecordSerializer(
        records,
        many=True
    )

    return Response(serializer.data)


@api_view(["POST"])
def approve_record(request, pk):

    record = EmissionRecord.objects.get(id=pk)

    record.status = "approved"
    record.save()

    return Response({
        "message": "Approved"
    })
from rest_framework.decorators import api_view
from rest_framework.response import Response

from tenants.models import Tenant
from .models import SourceUpload, EmissionRecord
from .serializers import EmissionRecordSerializer

from .parsers.sap_parser import parse_sap_csv
from .parsers.utility_parser import parse_utility_csv
from .parsers.travel_parser import parse_travel_csv

from .services.normalization_service import normalize_unit


@api_view(["POST"])
def upload_data(request):

    file = request.FILES["file"]
    source_type = request.data["source_type"]

    tenant = Tenant.objects.first()

    upload = SourceUpload.objects.create(
        tenant=tenant,
        source_type=source_type,
        file=file
    )

    file_path = upload.file.path

    records = []

    if source_type == "sap":
        records = parse_sap_csv(file_path)

    elif source_type == "utility":
        records = parse_utility_csv(file_path)

    elif source_type == "travel":
        records = parse_travel_csv(file_path)

    for item in records:

        value = item.get("quantity", 0)
        unit = item.get("unit", "unknown")

        normalized_value = normalize_unit(value, unit)

        EmissionRecord.objects.create(
            tenant=tenant,
            source_upload=upload,
            category=item.get("category", "unknown"),
            scope="scope_3",
            raw_data=item,
            normalized_value=normalized_value
        )

    return Response({
        "message": "Upload Successful"
    })


@api_view(["GET"])
def get_records(request):

    records = EmissionRecord.objects.all()

    serializer = EmissionRecordSerializer(
        records,
        many=True
    )

    return Response(serializer.data)


@api_view(["POST"])
def approve_record(request, pk):

    record = EmissionRecord.objects.get(id=pk)

    record.status = "approved"
    record.save()

    return Response({
        "message": "Approved"
    })
