from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SensorViewSet,
    MeasurementCreateView
)

# Создаем router для ViewSet
router = DefaultRouter()
router.register(r'sensors', SensorViewSet, basename='sensor')

urlpatterns = [
    # Используем router для автоматической генерации URL
    path('', include(router.urls)),
    
    # Endpoint для добавления измерений
    path('measurements/', MeasurementCreateView.as_view(), name='measurement-create'),
]

# Альтернативный вариант без ViewSet (раскомментируйте, если хотите использовать):
"""
from .views import (
    SensorListCreateView,
    SensorRetrieveUpdateView,
    MeasurementCreateView
)

urlpatterns = [
    # Список датчиков и создание нового
    path('sensors/', SensorListCreateView.as_view(), name='sensor-list'),
    
    # Детальная информация по датчику и его обновление
    path('sensors/<int:pk>/', SensorRetrieveUpdateView.as_view(), name='sensor-detail'),
    
    # Добавление измерения
    path('measurements/', MeasurementCreateView.as_view(), name='measurement-create'),
]
"""
