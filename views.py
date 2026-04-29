from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateAPIView, CreateAPIView
from .models import Sensor, Measurement
from .serializers import (
    SensorSerializer,
    SensorDetailSerializer,
    MeasurementCreateSerializer
)


class SensorViewSet(ModelViewSet):
    """
    ViewSet для работы с датчиками.
    Позволяет выполнять CRUD операции над датчиками.
    """
    queryset = Sensor.objects.all()
    
    def get_serializer_class(self):
        # Для детального просмотра используем SensorDetailSerializer
        if self.action == 'retrieve':
            return SensorDetailSerializer
        # Для остальных действий используем обычный SensorSerializer
        return SensorSerializer


# Альтернативный вариант с использованием отдельных представлений:

class SensorListCreateView(ListCreateAPIView):
    """
    API endpoint для получения списка датчиков и создания нового датчика.
    GET - список всех датчиков
    POST - создание нового датчика
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorRetrieveUpdateView(RetrieveUpdateAPIView):
    """
    API endpoint для получения информации по датчику и его обновления.
    GET - детальная информация по датчику с измерениями
    PATCH/PUT - обновление датчика
    """
    queryset = Sensor.objects.all()
    
    def get_serializer_class(self):
        # Для GET запроса используем детальный сериализатор
        if self.request.method == 'GET':
            return SensorDetailSerializer
        # Для PATCH/PUT используем обычный сериализатор
        return SensorSerializer


class MeasurementCreateView(CreateAPIView):
    """
    API endpoint для добавления нового измерения.
    POST - добавление измерения температуры
    """
    queryset = Measurement.objects.all()
    serializer_class = MeasurementCreateSerializer
