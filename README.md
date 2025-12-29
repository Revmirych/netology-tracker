# Трекер задач (To-Do Tracker)

## Описание проекта
Проект "Трекер задач" - API для приложения по управлению задачами. Приложение позволяет пользователям создавать, редактировать, отслеживать и анализировать задачи с возможностью категоризации, установки приоритетов и сроков выполнения.

## Основные возможности:

- Регистрация и аутентификация пользователей
- CRUD-операции для задач (создание, просмотр, изменение, удаление)
- Категории задач
- Приоритеты, статусы, дедлайны
- JWT-токены для авторизации
- Докеризация (Dockerfile и docker-compose)
- Аналитика и визуализация данных
- Фильтрация задач по различным критериям
- Изменение статусов задач (новая/в работе/сделано/др.)

## Быстрый старт

1. **Клонировать репозиторий:**
   ```sh
   git clone https://github.com/Revmirych/netology-tracker.git
   cd netology-tracker
   ```
2. **Создайть и активировать виртуальное окружение:**
   ```sh
   python -m venv venv
   venv\Scripts\activate  # Windows
   # или
   source venv/bin/activate # Linux/Mac
   ```
3. **Установить зависимости:**
   ```sh
   pip install -r requirements.txt
   ```
4. **Запустить сервер:**
   ```sh
   uvicorn app.main:app --reload
   ```
5. **Документация API:**
   Откройте [http://localhost:8000/docs](http://localhost:8000/docs)

## Запуск через Docker

```sh
docker-compose up --build
```

## Переменные окружения
- `POSTGRES_USER` — имя пользователя PostgreSQL (по умолчанию: postgres)
- `POSTGRES_PASSWORD` — пароль пользователя PostgreSQL (по умолчанию: postgres)
- `POSTGRES_DB` — имя базы данных PostgreSQL (по умолчанию: todo_db)
- `POSTGRES_HOST` — хост базы данных (по умолчанию: db)
- `POSTGRES_PORT` — порт базы данных (по умолчанию: 5432)
- `DATABASE_URL` — строка подключения к базе данных PostgreSQL

## Структура проекта
- `app/` — основной код приложения
- `app/models.py` — модели SQLAlchemy
- `app/schemas.py` — схемы Pydantic
- `app/database.py` — настройки базы данных
- `app/auth.py` — функции аутентификации
- `app/analytics.py` — функции аналитики
- `app/routers/` — роутеры API
- `alembic/` — миграции базы данных
- `tests/` — тесты
- `requirements.txt` — зависимости

## ERD (Entity Relationship Diagram)
-	** ERD-диаграмма **
    ![ERD-диаграмма](ERD-diagram.png)


## API Endpoints

### Пользователи
- `POST /users/register` - регистрация
- `POST /users/login` - логин
- `POST /users/change-password` - смена пароля
- `POST /users/refresh-token` - обновление токена

### Задачи
- `POST /tasks/` - создание задачи
- `GET /tasks/` - получение списка задач
- `GET /tasks/{id}` - получение задачи
- `PUT /tasks/{id}` - обновление задачи
- `DELETE /tasks/{id}` - удаление задачи
- `PATCH /tasks/{id}/status` - изменение статуса

### Категории
- `POST /categories/` - создание категории
- `GET /categories/` - получение списка категорий
- `GET /categories/{id}` - получение категории
- `PUT /categories/{id}` - обновление категории
- `DELETE /categories/{id}` - удаление категории

### Аналитика
- `GET /analytics/status-statistics` - статистика по статусам
- `GET /analytics/priority-statistics` - статистика по приоритетам
- `GET /analytics/category-statistics` - статистика по категориям
- `GET /analytics/status-chart` - диаграмма статусов
- `GET /analytics/priority-chart` - диаграмма приоритетов
- `GET /analytics/completion-trend-chart` - тренд выполнения
- `GET /analytics/full-report` - полный отчет

## Технологии

- **FastAPI** - фреймворк для создания API
- **SQLAlchemy** - ORM для работы с базой данных
- **PostgreSQL** - реляционная база данных
- **Alembic** - инструмент для миграций
- **Pydantic** - валидация данных
- **JWT** - аутентификация
- **Docker** - контейнеризация
- **pandas, matplotlib, seaborn** - аналитика и визуализация
- **pytest** - тестирование

## Миграции Alembic (через Docker)

1. Если папки `alembic/versions` нет, создайте её на хосте:
   ```bash
   mkdir -p alembic/versions
   ```
2. Пересоберите контейнеры:
   ```bash
   docker-compose up --build -d
   ```
3. Создайте новую миграцию (например, после изменения моделей):
   ```bash
   docker-compose exec web alembic revision --autogenerate -m "описание_миграции"
   ```
4. Примените миграции:
   ```bash
   docker-compose exec web alembic upgrade head
   ```

---

**Автор:** Rogalev Roman
