from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from decimal import Decimal
from .models import Sensor, Measurement


class SensorAPITestCase(APITestCase):
    """Тесты для API датчиков"""
    
    def setUp(self):
        """Подготовка данных для тестов"""
        self.sensor = Sensor.objects.create(
            name="ESP32",
            description="Тестовый датчик"
        )
    
    def test_get_sensors_list(self):
        """Тест получения списка датчиков"""
        response = self.client.get('/api/sensors/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'ESP32')
    
    def test_create_sensor(self):
        """Тест создания датчика"""
        data = {
            'name': 'DHT22',
            'description': 'Новый датчик'
        }
        response = self.client.post('/api/sensors/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Sensor.objects.count(), 2)
        self.assertEqual(response.data['name'], 'DHT22')
    
    def test_get_sensor_detail(self):
        """Тест получения детальной информации о датчике"""
        response = self.client.get(f'/api/sensors/{self.sensor.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'ESP32')
        self.assertIn('measurements', response.data)
    
    def test_update_sensor(self):
        """Тест обновления датчика"""
        data = {'description': 'Обновленное описание'}
        response = self.client.patch(f'/api/sensors/{self.sensor.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.sensor.refresh_from_db()
        self.assertEqual(self.sensor.description, 'Обновленное описание')
    
    def test_delete_sensor(self):
        """Тест удаления датчика"""
        response = self.client.delete(f'/api/sensors/{self.sensor.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Sensor.objects.count(), 0)


class MeasurementAPITestCase(APITestCase):
    """Тесты для API измерений"""
    
    def setUp(self):
        """Подготовка данных для тестов"""
        self.sensor = Sensor.objects.create(
            name="ESP32",
            description="Тестовый датчик"
        )
    
    def test_create_measurement(self):
        """Тест создания измерения"""
        data = {
            'sensor': self.sensor.id,
            'temperature': '22.5'
        }
        response = self.client.post('/api/measurements/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Measurement.objects.count(), 1)
        
        measurement = Measurement.objects.first()
        self.assertEqual(measurement.temperature, Decimal('22.5'))
        self.assertEqual(measurement.sensor, self.sensor)
    
    def test_measurement_appears_in_sensor_detail(self):
        """Тест отображения измерений в детальной информации датчика"""
        Measurement.objects.create(
            sensor=self.sensor,
            temperature=Decimal('23.0')
        )
        
        response = self.client.get(f'/api/sensors/{self.sensor.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['measurements']), 1)
        self.assertEqual(
            float(response.data['measurements'][0]['temperature']),
            23.0
        )


class ModelTestCase(TestCase):
    """Тесты для моделей"""
    
    def test_sensor_creation(self):
        """Тест создания датчика"""
        sensor = Sensor.objects.create(
            name="Test Sensor",
            description="Test Description"
        )
        self.assertEqual(str(sensor), "Test Sensor")
        self.assertEqual(sensor.name, "Test Sensor")
    
    def test_measurement_creation(self):
        """Тест создания измерения"""
        sensor = Sensor.objects.create(name="Test Sensor")
        measurement = Measurement.objects.create(
            sensor=sensor,
            temperature=Decimal('22.5')
        )
        self.assertEqual(measurement.sensor, sensor)
        self.assertEqual(measurement.temperature, Decimal('22.5'))
        self.assertIsNotNone(measurement.created_at)
    
    def test_measurement_cascade_delete(self):
        """Тест каскадного удаления измерений при удалении датчика"""
        sensor = Sensor.objects.create(name="Test Sensor")
        Measurement.objects.create(sensor=sensor, temperature=Decimal('22.5'))
        Measurement.objects.create(sensor=sensor, temperature=Decimal('23.0'))
        
        self.assertEqual(Measurement.objects.count(), 2)
        sensor.delete()
        self.assertEqual(Measurement.objects.count(), 0)
