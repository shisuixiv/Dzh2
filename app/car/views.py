from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework import mixins
from rest_framework.permissions import IsAuthenticated

from app.car.models import Car,CarType,CarTransmission
from app.car.serializers import CarSerializer,CarTransmissionSerializer,CarTypeSerializer

class CArViewsetsAPI(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticated]

class CarTyprviewsetsAPI(ModelViewSet):
    queryset = CarType.objects.all()
    serializer_class = CarTypeSerializer

class CarTransmissionViewsSetsAPI(ModelViewSet):
    queryset = CarTransmission.objects.all()
    serializer_class = CarTransmission

