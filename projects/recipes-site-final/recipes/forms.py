from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Recipe, Category, Ingredient, RecipeIngredient, RecipeCategory


class UserRegisterForm(UserCreationForm):
    """Форма регистрации пользователя"""
    email = forms.EmailField(required=True, label='Email')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Имя пользователя'
        self.fields['password1'].label = 'Пароль'
        self.fields['password2'].label = 'Подтверждение пароля'


class RecipeForm(forms.ModelForm):
    """Форма для создания и редактирования рецепта"""
    categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label='Категории'
    )

    class Meta:
        model = Recipe
        fields = ['title', 'description', 'cooking_steps', 'cooking_time', 'image', 'categories']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название рецепта'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Описание рецепта'}),
            'cooking_steps': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Опишите шаги приготовления'}),
            'cooking_time': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Время в минутах'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'cooking_steps': 'Шаги приготовления',
            'cooking_time': 'Время приготовления (минуты)',
            'image': 'Изображение',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # При редактировании устанавливаем начальные значения категорий
            self.fields['categories'].initial = self.instance.categories.all()


class RecipeIngredientForm(forms.ModelForm):
    """Форма для добавления ингредиента к рецепту"""
    ingredient = forms.ModelChoiceField(
        queryset=Ingredient.objects.all(),
        label='Ингредиент',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    quantity = forms.DecimalField(
        label='Количество',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    unit = forms.CharField(
        label='Единица измерения',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'г, мл, шт и т.д.'})
    )

    class Meta:
        model = RecipeIngredient
        fields = ['ingredient', 'quantity', 'unit']


class RecipeIngredientFormSet(forms.BaseFormSet):
    """FormSet для множественного добавления ингредиентов"""
    pass


