"""
Скрипт для наполнения базы данных тестовыми данными
Запуск: python manage.py shell < populate_db.py
Или: python manage.py shell, затем выполнить код из этого файла
"""

from django.contrib.auth.models import User
from recipes.models import Recipe, Category, Ingredient, RecipeIngredient, RecipeCategory

# Создание пользователей
if not User.objects.filter(username='chef1').exists():
    user1 = User.objects.create_user('chef1', 'chef1@example.com', 'password123')
    user1.first_name = 'Иван'
    user1.last_name = 'Поваров'
    user1.save()
else:
    user1 = User.objects.get(username='chef1')

if not User.objects.filter(username='chef2').exists():
    user2 = User.objects.create_user('chef2', 'chef2@example.com', 'password123')
    user2.first_name = 'Мария'
    user2.last_name = 'Кулинарова'
    user2.save()
else:
    user2 = User.objects.get(username='chef2')

# Создание категорий
categories_data = [
    {'name': 'Супы', 'description': 'Первые блюда'},
    {'name': 'Салаты', 'description': 'Овощные и мясные салаты'},
    {'name': 'Основные блюда', 'description': 'Горячие блюда'},
    {'name': 'Десерты', 'description': 'Сладкие блюда'},
    {'name': 'Выпечка', 'description': 'Хлеб, пироги, торты'},
]

categories = {}
for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(name=cat_data['name'], defaults=cat_data)
    categories[cat_data['name']] = cat

# Создание ингредиентов
ingredients_data = [
    {'name': 'Мука', 'unit': 'г'},
    {'name': 'Сахар', 'unit': 'г'},
    {'name': 'Яйца', 'unit': 'шт'},
    {'name': 'Молоко', 'unit': 'мл'},
    {'name': 'Масло сливочное', 'unit': 'г'},
    {'name': 'Помидоры', 'unit': 'шт'},
    {'name': 'Лук', 'unit': 'шт'},
    {'name': 'Морковь', 'unit': 'шт'},
    {'name': 'Картофель', 'unit': 'шт'},
    {'name': 'Куриное филе', 'unit': 'г'},
    {'name': 'Сыр', 'unit': 'г'},
    {'name': 'Сметана', 'unit': 'г'},
]

ingredients = {}
for ing_data in ingredients_data:
    ing, created = Ingredient.objects.get_or_create(name=ing_data['name'], defaults=ing_data)
    ingredients[ing_data['name']] = ing

# Создание рецептов
recipes_data = [
    {
        'title': 'Борщ классический',
        'description': 'Традиционный украинский борщ с мясом и овощами. Сытное и ароматное блюдо, которое понравится всей семье.',
        'cooking_steps': '''1. Сварить мясной бульон
2. Нарезать овощи: свеклу, капусту, морковь, лук
3. Обжарить лук и морковь
4. Добавить свеклу и тушить
5. Добавить овощи в бульон
6. Варить до готовности
7. Подавать со сметаной''',
        'cooking_time': 120,
        'author': user1,
        'categories': ['Супы'],
        'ingredients': [
            {'name': 'Картофель', 'quantity': 500, 'unit': 'г'},
            {'name': 'Морковь', 'quantity': 2, 'unit': 'шт'},
            {'name': 'Лук', 'quantity': 1, 'unit': 'шт'},
            {'name': 'Сметана', 'quantity': 100, 'unit': 'г'},
        ]
    },
    {
        'title': 'Цезарь с курицей',
        'description': 'Классический салат Цезарь с курицей, сыром и соусом. Идеальное блюдо для обеда или ужина.',
        'cooking_steps': '''1. Обжарить куриное филе до готовности
2. Нарезать салат романо
3. Приготовить соус Цезарь
4. Натереть сыр пармезан
5. Смешать все ингредиенты
6. Подавать сразу после приготовления''',
        'cooking_time': 30,
        'author': user2,
        'categories': ['Салаты'],
        'ingredients': [
            {'name': 'Куриное филе', 'quantity': 300, 'unit': 'г'},
            {'name': 'Сыр', 'quantity': 100, 'unit': 'г'},
        ]
    },
    {
        'title': 'Паста карбонара',
        'description': 'Итальянская паста с беконом, яйцами и сыром. Простое и вкусное блюдо, которое готовится за 20 минут.',
        'cooking_steps': '''1. Сварить пасту аль денте
2. Обжарить бекон до хрустящей корочки
3. Взбить яйца с тертым сыром
4. Смешать пасту с беконом
5. Добавить яичную смесь, постоянно помешивая
6. Подавать горячим с черным перцем''',
        'cooking_time': 20,
        'author': user1,
        'categories': ['Основные блюда'],
        'ingredients': [
            {'name': 'Яйца', 'quantity': 3, 'unit': 'шт'},
            {'name': 'Сыр', 'quantity': 150, 'unit': 'г'},
        ]
    },
    {
        'title': 'Шоколадный торт',
        'description': 'Нежный шоколадный торт с кремом. Идеальный десерт для особых случаев.',
        'cooking_steps': '''1. Растопить шоколад и масло
2. Взбить яйца с сахаром
3. Смешать с шоколадом
4. Добавить муку
5. Выпекать в духовке 40 минут при 180°C
6. Остудить и украсить кремом''',
        'cooking_time': 60,
        'author': user2,
        'categories': ['Десерты', 'Выпечка'],
        'ingredients': [
            {'name': 'Мука', 'quantity': 200, 'unit': 'г'},
            {'name': 'Сахар', 'quantity': 200, 'unit': 'г'},
            {'name': 'Яйца', 'quantity': 4, 'unit': 'шт'},
            {'name': 'Масло сливочное', 'quantity': 150, 'unit': 'г'},
        ]
    },
    {
        'title': 'Омлет с помидорами',
        'description': 'Простой и быстрый завтрак. Нежный омлет с сочными помидорами.',
        'cooking_steps': '''1. Нарезать помидоры
2. Взбить яйца с молоком
3. Обжарить помидоры на сковороде
4. Залить яичной смесью
5. Готовить на среднем огне 5-7 минут
6. Подавать горячим''',
        'cooking_time': 15,
        'author': user1,
        'categories': ['Основные блюда'],
        'ingredients': [
            {'name': 'Яйца', 'quantity': 3, 'unit': 'шт'},
            {'name': 'Молоко', 'quantity': 50, 'unit': 'мл'},
            {'name': 'Помидоры', 'quantity': 2, 'unit': 'шт'},
        ]
    },
]

for recipe_data in recipes_data:
    recipe, created = Recipe.objects.get_or_create(
        title=recipe_data['title'],
        defaults={
            'description': recipe_data['description'],
            'cooking_steps': recipe_data['cooking_steps'],
            'cooking_time': recipe_data['cooking_time'],
            'author': recipe_data['author'],
        }
    )
    
    if created:
        # Добавляем категории
        for cat_name in recipe_data['categories']:
            RecipeCategory.objects.get_or_create(
                recipe=recipe,
                category=categories[cat_name]
            )
        
        # Добавляем ингредиенты
        for ing_data in recipe_data['ingredients']:
            RecipeIngredient.objects.get_or_create(
                recipe=recipe,
                ingredient=ingredients[ing_data['name']],
                defaults={
                    'quantity': ing_data['quantity'],
                    'unit': ing_data['unit'],
                }
            )

print("База данных успешно заполнена!")
print(f"Создано пользователей: {User.objects.count()}")
print(f"Создано категорий: {Category.objects.count()}")
print(f"Создано ингредиентов: {Ingredient.objects.count()}")
print(f"Создано рецептов: {Recipe.objects.count()}")


