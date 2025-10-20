# Web FEFU 2025 Project

Django проект.

## Маршруты

- `/` - Главная страница
- `/about/` - О нас
- `/student/<id>/` - Профиль студента
- `/course/<slug>/` - Информация о курсе

## Установка

1. `python -m venv .venv`
2. `source .venv/bin/activate` (Linux/Mac) или `.venv\Scripts\activate` (Windows)
3. `pip install django`
4. `python manage.py runserver`