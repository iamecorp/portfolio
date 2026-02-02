from django.contrib import admin
from .models import Recipe, Category, Ingredient, RecipeCategory, RecipeIngredient


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ['name', 'unit']
    search_fields = ['name']


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 1


class RecipeCategoryInline(admin.TabularInline):
    model = RecipeCategory
    extra = 1


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'cooking_time', 'created_at']
    list_filter = ['created_at', 'categories']
    search_fields = ['title', 'description']
    inlines = [RecipeIngredientInline, RecipeCategoryInline]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(RecipeCategory)
class RecipeCategoryAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'category', 'added_at']


@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'ingredient', 'quantity', 'unit']


