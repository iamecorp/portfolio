"""
FastAPI приложение для доступа к базе данных рецептов
Дополнительное задание
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipes_project.settings')
django.setup()

from recipes.models import Recipe, Category, Ingredient, RecipeIngredient, RecipeCategory
from django.contrib.auth.models import User

app = FastAPI(title="Recipes API", description="API для работы с рецептами")

# CORS для возможности запросов с фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic модели для сериализации
class IngredientResponse(BaseModel):
    id: int
    name: str
    unit: str

    class Config:
        from_attributes = True


class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        from_attributes = True


class RecipeIngredientResponse(BaseModel):
    ingredient: IngredientResponse
    quantity: float
    unit: Optional[str] = None

    class Config:
        from_attributes = True


class RecipeResponse(BaseModel):
    id: int
    title: str
    description: str
    cooking_steps: str
    cooking_time: int
    author: str
    created_at: str
    categories: List[CategoryResponse] = []
    ingredients: List[RecipeIngredientResponse] = []

    class Config:
        from_attributes = True


class RecipeCreate(BaseModel):
    title: str
    description: str
    cooking_steps: str
    cooking_time: int
    author_id: int
    category_ids: List[int] = []


class RecipeUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    cooking_steps: Optional[str] = None
    cooking_time: Optional[int] = None


class IngredientCreate(BaseModel):
    name: str
    unit: str = "г"


class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None


# READ запросы

@app.get("/", summary="Главная страница API")
async def root():
    return {
        "message": "Добро пожаловать в Recipes API",
        "endpoints": {
            "recipes": "/api/recipes",
            "recipe_by_name": "/api/recipes/by-name/{name}",
            "recipes_by_ingredient": "/api/recipes/by-ingredient/{ingredient_name}",
            "recipes_by_category": "/api/recipes/by-category/{category_id}",
        }
    }


@app.get("/api/recipes", response_model=List[RecipeResponse], summary="Получить все рецепты")
async def get_all_recipes():
    """Получение списка всех рецептов"""
    recipes = Recipe.objects.all().select_related('author').prefetch_related('categories', 'ingredients')
    result = []
    for recipe in recipes:
        recipe_data = {
            'id': recipe.id,
            'title': recipe.title,
            'description': recipe.description,
            'cooking_steps': recipe.cooking_steps,
            'cooking_time': recipe.cooking_time,
            'author': recipe.author.username,
            'created_at': recipe.created_at.isoformat(),
            'categories': [CategoryResponse(id=c.id, name=c.name, description=c.description) 
                          for c in recipe.categories.all()],
            'ingredients': []
        }
        
        # Получаем ингредиенты через RecipeIngredient
        recipe_ingredients = RecipeIngredient.objects.filter(recipe=recipe).select_related('ingredient')
        for ri in recipe_ingredients:
            recipe_data['ingredients'].append(RecipeIngredientResponse(
                ingredient=IngredientResponse(id=ri.ingredient.id, name=ri.ingredient.name, unit=ri.ingredient.unit),
                quantity=float(ri.quantity),
                unit=ri.unit
            ))
        
        result.append(RecipeResponse(**recipe_data))
    
    return result


@app.get("/api/recipes/{recipe_id}", response_model=RecipeResponse, summary="Получить рецепт по ID")
async def get_recipe_by_id(recipe_id: int):
    """Получение рецепта по его ID"""
    try:
        recipe = Recipe.objects.get(pk=recipe_id)
    except Recipe.DoesNotExist:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    
    recipe_data = {
        'id': recipe.id,
        'title': recipe.title,
        'description': recipe.description,
        'cooking_steps': recipe.cooking_steps,
        'cooking_time': recipe.cooking_time,
        'author': recipe.author.username,
        'created_at': recipe.created_at.isoformat(),
        'categories': [CategoryResponse(id=c.id, name=c.name, description=c.description) 
                      for c in recipe.categories.all()],
        'ingredients': []
    }
    
    recipe_ingredients = RecipeIngredient.objects.filter(recipe=recipe).select_related('ingredient')
    for ri in recipe_ingredients:
        recipe_data['ingredients'].append(RecipeIngredientResponse(
            ingredient=IngredientResponse(id=ri.ingredient.id, name=ri.ingredient.name, unit=ri.ingredient.unit),
            quantity=float(ri.quantity),
            unit=ri.unit
        ))
    
    return RecipeResponse(**recipe_data)


@app.get("/api/recipes/by-name/{name}", response_model=List[RecipeResponse], summary="Получить рецепт по названию")
async def get_recipe_by_name(name: str):
    """Получение рецептов по названию (поиск по частичному совпадению)"""
    recipes = Recipe.objects.filter(title__icontains=name).select_related('author').prefetch_related('categories', 'ingredients')
    
    if not recipes.exists():
        raise HTTPException(status_code=404, detail=f"Рецепты с названием '{name}' не найдены")
    
    result = []
    for recipe in recipes:
        recipe_data = {
            'id': recipe.id,
            'title': recipe.title,
            'description': recipe.description,
            'cooking_steps': recipe.cooking_steps,
            'cooking_time': recipe.cooking_time,
            'author': recipe.author.username,
            'created_at': recipe.created_at.isoformat(),
            'categories': [CategoryResponse(id=c.id, name=c.name, description=c.description) 
                          for c in recipe.categories.all()],
            'ingredients': []
        }
        
        recipe_ingredients = RecipeIngredient.objects.filter(recipe=recipe).select_related('ingredient')
        for ri in recipe_ingredients:
            recipe_data['ingredients'].append(RecipeIngredientResponse(
                ingredient=IngredientResponse(id=ri.ingredient.id, name=ri.ingredient.name, unit=ri.ingredient.unit),
                quantity=float(ri.quantity),
                unit=ri.unit
            ))
        
        result.append(RecipeResponse(**recipe_data))
    
    return result


@app.get("/api/recipes/by-ingredient/{ingredient_name}", response_model=List[RecipeResponse], summary="Получить рецепты по ингредиенту")
async def get_recipes_by_ingredient(ingredient_name: str):
    """Получение всех рецептов, содержащих указанный ингредиент"""
    try:
        ingredient = Ingredient.objects.get(name__icontains=ingredient_name)
    except Ingredient.DoesNotExist:
        raise HTTPException(status_code=404, detail=f"Ингредиент '{ingredient_name}' не найден")
    
    recipes = Recipe.objects.filter(ingredients=ingredient).distinct().select_related('author').prefetch_related('categories', 'ingredients')
    
    result = []
    for recipe in recipes:
        recipe_data = {
            'id': recipe.id,
            'title': recipe.title,
            'description': recipe.description,
            'cooking_steps': recipe.cooking_steps,
            'cooking_time': recipe.cooking_time,
            'author': recipe.author.username,
            'created_at': recipe.created_at.isoformat(),
            'categories': [CategoryResponse(id=c.id, name=c.name, description=c.description) 
                          for c in recipe.categories.all()],
            'ingredients': []
        }
        
        recipe_ingredients = RecipeIngredient.objects.filter(recipe=recipe).select_related('ingredient')
        for ri in recipe_ingredients:
            recipe_data['ingredients'].append(RecipeIngredientResponse(
                ingredient=IngredientResponse(id=ri.ingredient.id, name=ri.ingredient.name, unit=ri.ingredient.unit),
                quantity=float(ri.quantity),
                unit=ri.unit
            ))
        
        result.append(RecipeResponse(**recipe_data))
    
    return result


@app.get("/api/recipes/by-category/{category_id}", response_model=List[RecipeResponse], summary="Получить рецепты по категории")
async def get_recipes_by_category(category_id: int):
    """Получение всех рецептов указанной категории"""
    try:
        category = Category.objects.get(pk=category_id)
    except Category.DoesNotExist:
        raise HTTPException(status_code=404, detail="Категория не найдена")
    
    recipes = Recipe.objects.filter(categories=category).select_related('author').prefetch_related('categories', 'ingredients')
    
    result = []
    for recipe in recipes:
        recipe_data = {
            'id': recipe.id,
            'title': recipe.title,
            'description': recipe.description,
            'cooking_steps': recipe.cooking_steps,
            'cooking_time': recipe.cooking_time,
            'author': recipe.author.username,
            'created_at': recipe.created_at.isoformat(),
            'categories': [CategoryResponse(id=c.id, name=c.name, description=c.description) 
                          for c in recipe.categories.all()],
            'ingredients': []
        }
        
        recipe_ingredients = RecipeIngredient.objects.filter(recipe=recipe).select_related('ingredient')
        for ri in recipe_ingredients:
            recipe_data['ingredients'].append(RecipeIngredientResponse(
                ingredient=IngredientResponse(id=ri.ingredient.id, name=ri.ingredient.name, unit=ri.ingredient.unit),
                quantity=float(ri.quantity),
                unit=ri.unit
            ))
        
        result.append(RecipeResponse(**recipe_data))
    
    return result


@app.get("/api/categories", response_model=List[CategoryResponse], summary="Получить все категории")
async def get_all_categories():
    """Получение списка всех категорий"""
    categories = Category.objects.all()
    return [CategoryResponse(id=c.id, name=c.name, description=c.description) for c in categories]


@app.get("/api/ingredients", response_model=List[IngredientResponse], summary="Получить все ингредиенты")
async def get_all_ingredients():
    """Получение списка всех ингредиентов"""
    ingredients = Ingredient.objects.all()
    return [IngredientResponse(id=i.id, name=i.name, unit=i.unit) for i in ingredients]


# WRITE запросы (дополнительное задание 2*)

@app.post("/api/recipes", response_model=RecipeResponse, summary="Создать новый рецепт")
async def create_recipe(recipe_data: RecipeCreate):
    """Создание нового рецепта"""
    try:
        author = User.objects.get(pk=recipe_data.author_id)
    except User.DoesNotExist:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    
    recipe = Recipe.objects.create(
        title=recipe_data.title,
        description=recipe_data.description,
        cooking_steps=recipe_data.cooking_steps,
        cooking_time=recipe_data.cooking_time,
        author=author
    )
    
    # Добавляем категории
    for category_id in recipe_data.category_ids:
        try:
            category = Category.objects.get(pk=category_id)
            RecipeCategory.objects.get_or_create(recipe=recipe, category=category)
        except Category.DoesNotExist:
            pass
    
    # Возвращаем созданный рецепт
    return await get_recipe_by_id(recipe.id)


@app.put("/api/recipes/{recipe_id}", response_model=RecipeResponse, summary="Обновить рецепт")
async def update_recipe(recipe_id: int, recipe_data: RecipeUpdate):
    """Обновление рецепта"""
    try:
        recipe = Recipe.objects.get(pk=recipe_id)
    except Recipe.DoesNotExist:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    
    if recipe_data.title is not None:
        recipe.title = recipe_data.title
    if recipe_data.description is not None:
        recipe.description = recipe_data.description
    if recipe_data.cooking_steps is not None:
        recipe.cooking_steps = recipe_data.cooking_steps
    if recipe_data.cooking_time is not None:
        recipe.cooking_time = recipe_data.cooking_time
    
    recipe.save()
    
    return await get_recipe_by_id(recipe.id)


@app.post("/api/ingredients", response_model=IngredientResponse, summary="Создать новый ингредиент")
async def create_ingredient(ingredient_data: IngredientCreate):
    """Создание нового ингредиента"""
    ingredient, created = Ingredient.objects.get_or_create(
        name=ingredient_data.name,
        defaults={'unit': ingredient_data.unit}
    )
    
    if not created:
        raise HTTPException(status_code=400, detail="Ингредиент с таким названием уже существует")
    
    return IngredientResponse(id=ingredient.id, name=ingredient.name, unit=ingredient.unit)


@app.post("/api/categories", response_model=CategoryResponse, summary="Создать новую категорию")
async def create_category(category_data: CategoryCreate):
    """Создание новой категории"""
    category = Category.objects.create(
        name=category_data.name,
        description=category_data.description
    )
    
    return CategoryResponse(id=category.id, name=category.name, description=category.description)


@app.post("/api/recipes/{recipe_id}/ingredients", summary="Добавить ингредиент к рецепту")
async def add_ingredient_to_recipe(recipe_id: int, ingredient_id: int, quantity: float, unit: Optional[str] = None):
    """Добавление ингредиента к рецепту"""
    try:
        recipe = Recipe.objects.get(pk=recipe_id)
        ingredient = Ingredient.objects.get(pk=ingredient_id)
    except Recipe.DoesNotExist:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    except Ingredient.DoesNotExist:
        raise HTTPException(status_code=404, detail="Ингредиент не найден")
    
    recipe_ingredient, created = RecipeIngredient.objects.get_or_create(
        recipe=recipe,
        ingredient=ingredient,
        defaults={'quantity': quantity, 'unit': unit or ingredient.unit}
    )
    
    if not created:
        recipe_ingredient.quantity = quantity
        recipe_ingredient.unit = unit or ingredient.unit
        recipe_ingredient.save()
    
    return {"message": "Ингредиент успешно добавлен к рецепту"}


@app.delete("/api/recipes/{recipe_id}/ingredients/{ingredient_id}", summary="Удалить ингредиент из рецепта")
async def remove_ingredient_from_recipe(recipe_id: int, ingredient_id: int):
    """Удаление ингредиента из рецепта"""
    try:
        recipe_ingredient = RecipeIngredient.objects.get(recipe_id=recipe_id, ingredient_id=ingredient_id)
    except RecipeIngredient.DoesNotExist:
        raise HTTPException(status_code=404, detail="Ингредиент не найден в рецепте")
    
    recipe_ingredient.delete()
    
    return {"message": "Ингредиент успешно удален из рецепта"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


