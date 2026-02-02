# Сайт рецептов

Итоговая аттестация по программе "Веб-разработка на Python"

## Описание

Веб-приложение для публикации и просмотра рецептов блюд на Django.

## Функционал

- Регистрация и авторизация пользователей
- Добавление рецептов с изображениями
- Просмотр рецептов других пользователей
- Поиск рецептов по названию
- Фильтрация по категориям
- REST API на FastAPI (дополнительное задание)

## Установка

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## Заполнение тестовыми данными

```bash
python manage.py shell
```

Затем выполните код из файла `populate_db.py`

## Запуск

```bash
python manage.py runserver
```

## FastAPI (дополнительное задание)

```bash
uvicorn api.main:app --reload
```

Документация API: http://127.0.0.1:8000/docs

## Модели

- Recipe - рецепты
- Category - категории
- Ingredient - ингредиенты
- RecipeCategory - связь рецептов и категорий
- RecipeIngredient - связь рецептов и ингредиентов

## Технологии

- Django 4.2.7
- FastAPI 0.104.1
- SQLite
