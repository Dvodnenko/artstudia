# Docker Setup для Semester Project

Этот проект включает полную Docker-конфигурацию с контейнерами для:
- **PostgreSQL** - База данных
- **Redis** - Кеширование и сессии
- **FastAPI Backend** - Python API сервер
- **React Frontend** - Фронтенд приложение

## Быстрый старт

### Для разработки (с hot reload):
```bash
./docker-manager.sh dev-up
```

### Для продакшена:
```bash
./docker-manager.sh prod-up
```

## Структура файлов

- `Dockerfile.backend` - Docker образ для FastAPI приложения
- `Dockerfile.frontend` - Docker образ для React приложения (продакшен)
- `Dockerfile.frontend.dev` - Docker образ для React с hot reload
- `docker-compose.yml` - Продакшен конфигурация
- `docker-compose.dev.yml` - Разработка конфигурация
- `docker-manager.sh` - Скрипт для управления контейнерами
- `.dockerignore` - Исключения для Docker сборки

## Команды управления

Используйте скрипт `docker-manager.sh` для управления:

```bash
# Разработка
./docker-manager.sh dev-up      # Запуск dev среды
./docker-manager.sh dev-down    # Остановка dev среды

# Продакшен  
./docker-manager.sh prod-up     # Запуск prod среды
./docker-manager.sh prod-down   # Остановка prod среды

# Сборка
./docker-manager.sh build       # Сборка всех образов
./docker-manager.sh rebuild     # Пересборка с нуля

# Управление
./docker-manager.sh logs        # Просмотр логов
./docker-manager.sh clean       # Очистка всех ресурсов
./docker-manager.sh migrate     # Запуск миграций БД

# Отладка
./docker-manager.sh shell-be    # Shell в backend контейнере
./docker-manager.sh shell-fe    # Shell в frontend контейнере
```

## Порты

| Сервис | Порт | URL |
|--------|------|-----|
| Frontend | 3000 | http://localhost:3000 |
| Backend API | 8000 | http://localhost:8000 |
| PostgreSQL | 5433 | localhost:5433 |
| Redis | 6380 | localhost:6380 |

## Переменные окружения

### Backend
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string  
- `SECRET_KEY` - JWT secret key
- `DEBUG` - Debug режим (true/false)
- `ALLOWED_HOSTS` - Разрешенные хосты

### Frontend
- `VITE_API_URL` - URL для API запросов

## Volumes

- `postgres_data` / `postgres_dev_data` - Данные PostgreSQL
- `redis_data` / `redis_dev_data` - Данные Redis

## Разработка vs Продакшен

### Режим разработки (`docker-compose.dev.yml`):
- Hot reload для React (Vite dev server)
- Hot reload для FastAPI (uvicorn --reload)
- Volumes для live code editing
- Debug режим включен
- Отдельные контейнеры с суффиксом `_dev`

### Продакшен режим (`docker-compose.yml`):
- React собирается и подается через Nginx
- FastAPI запускается в production режиме
- Нет volumes для кода
- Debug режим выключен
- Nginx proxy для API запросов

## Миграции базы данных

После запуска контейнеров выполните миграции:

```bash
./docker-manager.sh migrate
```

Или вручную:
```bash
# Для dev
docker-compose -f docker-compose.dev.yml exec backend alembic upgrade head

# Для prod  
docker-compose exec backend alembic upgrade head
```

## Отладка

### Просмотр логов:
```bash
./docker-manager.sh logs
# или для dev среды
./docker-manager.sh logs dev
```

### Подключение к контейнерам:
```bash
# Backend shell
./docker-manager.sh shell-be

# Frontend shell  
./docker-manager.sh shell-fe
```

### Подключение к базе данных:
```bash
docker-compose exec postgres psql -U postgres -d semester_project
```

### Подключение к Redis:
```bash
docker-compose exec redis redis-cli
```

## Очистка

Для полной очистки всех Docker ресурсов:
```bash
./docker-manager.sh clean
```

⚠️ **Внимание**: Это удалит все контейнеры, сети и volumes проекта!

## Требования

- Docker
- Docker Compose
- Bash (для `docker-manager.sh`)

## Troubleshooting

### Порты заняты
Если порты 3000, 8000, 5432 или 6379 заняты, измените их в docker-compose файлах.

### Проблемы с правами
На Linux может потребоваться:
```bash
sudo chown -R $USER:$USER .
```

### Проблемы сборки
Попробуйте полную пересборку:
```bash
./docker-manager.sh rebuild
```
