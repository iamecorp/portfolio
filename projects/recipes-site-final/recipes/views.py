from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
import random

from .models import Recipe, Category, Ingredient, RecipeIngredient, RecipeCategory
from .forms import UserRegisterForm, RecipeForm, RecipeIngredientForm


def home(request):
    """Главная страница с 5 случайными рецептами"""
    recipes = list(Recipe.objects.all())
    random_recipes = random.sample(recipes, min(5, len(recipes))) if recipes else []
    
    context = {
        'recipes': random_recipes,
    }
    return render(request, 'recipes/home.html', context)


def recipe_detail(request, pk):
    """Детальная страница рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    ingredients = RecipeIngredient.objects.filter(recipe=recipe)
    categories = recipe.categories.all()
    
    context = {
        'recipe': recipe,
        'ingredients': ingredients,
        'categories': categories,
    }
    return render(request, 'recipes/recipe_detail.html', context)


def recipe_list(request):
    """Список всех рецептов"""
    recipes = Recipe.objects.all()
    
    # Поиск
    search_query = request.GET.get('search', '')
    if search_query:
        recipes = recipes.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Фильтр по категории
    category_id = request.GET.get('category', '')
    if category_id:
        recipes = recipes.filter(categories__id=category_id)
    
    # Пагинация
    paginator = Paginator(recipes, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }
    return render(request, 'recipes/recipe_list.html', context)


@login_required
def recipe_create(request):
    """Создание нового рецепта"""
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            
            # Сохранение категорий
            categories = form.cleaned_data.get('categories')
            if categories:
                for category in categories:
                    RecipeCategory.objects.get_or_create(recipe=recipe, category=category)
            
            messages.success(request, 'Рецепт успешно создан!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    
    context = {
        'form': form,
        'title': 'Добавить рецепт',
    }
    return render(request, 'recipes/recipe_form.html', context)


@login_required
def recipe_edit(request, pk):
    """Редактирование рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    
    # Проверка прав доступа
    if recipe.author != request.user:
        messages.error(request, 'Вы можете редактировать только свои рецепты!')
        return redirect('recipe_detail', pk=pk)
    
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            recipe = form.save()
            
            # Обновление категорий
            categories = form.cleaned_data.get('categories')
            RecipeCategory.objects.filter(recipe=recipe).delete()
            if categories:
                for category in categories:
                    RecipeCategory.objects.get_or_create(recipe=recipe, category=category)
            
            messages.success(request, 'Рецепт успешно обновлен!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
        form.fields['categories'].initial = recipe.categories.all()
    
    context = {
        'form': form,
        'recipe': recipe,
        'title': 'Редактировать рецепт',
    }
    return render(request, 'recipes/recipe_form.html', context)


@login_required
def recipe_delete(request, pk):
    """Удаление рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    
    # Проверка прав доступа
    if recipe.author != request.user:
        messages.error(request, 'Вы можете удалять только свои рецепты!')
        return redirect('recipe_detail', pk=pk)
    
    if request.method == 'POST':
        recipe.delete()
        messages.success(request, 'Рецепт успешно удален!')
        return redirect('home')
    
    context = {
        'recipe': recipe,
    }
    return render(request, 'recipes/recipe_confirm_delete.html', context)


def register(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    
    context = {
        'form': form,
    }
    return render(request, 'recipes/register.html', context)


from django.contrib.auth.views import LoginView, LogoutView

class CustomLoginView(LoginView):
    template_name = 'recipes/login.html'
    redirect_authenticated_user = True


