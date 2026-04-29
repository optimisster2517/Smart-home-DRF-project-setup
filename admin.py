from django.contrib import admin
from .models import Sensor, Measurement


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    """Настройка отображения датчиков в админ-панели"""
    list_display = ['id', 'name', 'description']
    list_display_links = ['id', 'name']
    search_fields = ['name', 'description']


@admin.register(Measurement)
class MeasurementAdmin(admin.ModelAdmin):
    """Настройка отображения измерений в админ-панели"""
    list_display = ['id', 'sensor', 'temperature', 'created_at', 'has_image']
    list_display_links = ['id']
    list_filter = ['sensor', 'created_at']
    search_fields = ['sensor__name']
    readonly_fields = ['created_at']
    
    def has_image(self, obj):
        """Проверка наличия изображения"""
        return bool(obj.image)
    has_image.boolean = True
    has_image.short_description = 'Есть фото'
