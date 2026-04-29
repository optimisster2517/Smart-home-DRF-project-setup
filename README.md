# Умный дом - REST API для управления датчиками температуры

## Описание проекта

REST API для управления датчиками температуры в системе "Умный дом". Датчики могут записывать показания температуры и прикреплять фотографии.

## Установка и запуск

### 1. Установите зависимости

```bash
pip install -r requirements.txt
```

### 2. Настройте базу данных PostgreSQL

Создайте базу данных:
```sql
CREATE DATABASE smart_home;
```

### 3. Настройте settings.py

Добавьте в `INSTALLED_APPS`:
```python
INSTALLED_APPS = [
    ...
    'rest_framework',
    'measurement',  # ваше приложение
]
```

Настройте подключение к БД:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'smart_home',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Настройте медиа-файлы:
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Добавьте URL проекта в главный `urls.py`:
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('measurement.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 4. Примените миграции

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Создайте суперпользователя (опционально)

```bash
python manage.py createsuperuser
```

### 6. Запустите сервер

```bash
python manage.py runserver
```

## API Endpoints

### Датчики

#### Получить список всех датчиков
```http
GET /api/sensors/
```

Ответ:
```json
[
  {
    "id": 1,
    "name": "ESP32",
    "description": "Датчик на кухне"
  }
]
```

#### Создать датчик
```http
POST /api/sensors/
Content-Type: application/json

{
  "name": "ESP32",
  "description": "Датчик на кухне за холодильником"
}
```

#### Получить информацию о датчике
```http
GET /api/sensors/{id}/
```

Ответ:
```json
{
  "id": 1,
  "name": "ESP32",
  "description": "Датчик на балконе",
  "measurements": [
    {
      "temperature": 22.3,
      "created_at": "2024-01-15T10:30:00Z",
      "image": null
    },
    {
      "temperature": 22.5,
      "created_at": "2024-01-15T10:35:00Z",
      "image": "/media/measurements/photo.jpg"
    }
  ]
}
```

#### Обновить датчик
```http
PATCH /api/sensors/{id}/
Content-Type: application/json

{
  "description": "Перенес датчик на балкон"
}
```

#### Удалить датчик
```http
DELETE /api/sensors/{id}/
```

### Измерения

#### Добавить измерение
```http
POST /api/measurements/
Content-Type: application/json

{
  "sensor": 1,
  "temperature": 22.5
}
```

#### Добавить измерение с изображением
```http
POST /api/measurements/
Content-Type: multipart/form-data

sensor: 1
temperature: 22.5
image: [файл изображения]
```

## Модели данных

### Sensor (Датчик)
- `id` - уникальный идентификатор
- `name` - название датчика
- `description` - описание (опционально)

### Measurement (Измерение)
- `id` - уникальный идентификатор
- `sensor` - ссылка на датчик
- `temperature` - температура (Decimal, 2 знака после запятой)
- `created_at` - дата и время измерения (автоматически)
- `image` - изображение (опционально)

## Структура проекта

```
smart_home/
├── models.py          # Модели данных
├── serializers.py     # Сериализаторы DRF
├── views.py           # Представления API
├── urls.py            # Маршруты API
├── admin.py           # Настройки админ-панели
├── requirements.txt   # Зависимости
└── requests.http      # Примеры HTTP запросов
```

## Технологии

- Python 3.x
- Django 4.2+
- Django REST Framework 3.14+
- PostgreSQL
- Pillow (для работы с изображениями)

## Примеры использования

Все примеры HTTP-запросов находятся в файле `requests.http`. Вы можете использовать их с расширениями типа REST Client для VS Code или любым другим HTTP-клиентом.

## Тестирование

Вы можете протестировать API через:
- Browsable API DRF: `http://localhost:8000/api/`
- Admin панель: `http://localhost:8000/admin/`
- HTTP-клиенты (Postman, Insomnia, curl)
- Файл `requests.http` с примерами запросов

## Дополнительные возможности

### Фильтрация и сортировка

Вы можете расширить функциональность, добавив:
- Фильтрацию датчиков по названию
- Сортировку измерений по дате
- Пагинацию для больших списков

### Валидация

Добавлена базовая валидация:
- Температура хранится с точностью до 2 знаков после запятой
- Изображения являются опциональными
- Дата создания проставляется автоматически


