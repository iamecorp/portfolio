"""
Базовый класс Animal и производные классы для системы учета питомника
Реализует инкапсуляцию и наследование
"""

from datetime import date
from typing import List


class Animal:
    """Родительский класс для всех животных"""
    
    def __init__(self, name: str, birth_date: date):
        """
        Конструктор базового класса Animal
        
        Args:
            name: Имя животного
            birth_date: Дата рождения
        """
        self._name = name
        self._birth_date = birth_date
        self._commands: List[str] = []
    
    @property
    def name(self) -> str:
        """Получить имя животного"""
        return self._name
    
    @property
    def birth_date(self) -> date:
        """Получить дату рождения"""
        return self._birth_date
    
    @property
    def commands(self) -> List[str]:
        """Получить список команд (только для чтения)"""
        return self._commands.copy()
    
    def add_command(self, command: str) -> None:
        """
        Добавить команду животному
        
        Args:
            command: Название команды
        """
        if command and command not in self._commands:
            self._commands.append(command)
    
    def get_commands(self) -> List[str]:
        """
        Получить список всех команд
        
        Returns:
            Список команд
        """
        return self._commands.copy()
    
    def get_age(self) -> int:
        """
        Вычислить возраст животного в годах
        
        Returns:
            Возраст в годах
        """
        today = date.today()
        age = today.year - self._birth_date.year
        if (today.month, today.day) < (self._birth_date.month, self._birth_date.day):
            age -= 1
        return age
    
    def __str__(self) -> str:
        """Строковое представление животного"""
        commands_str = ", ".join(self._commands) if self._commands else "нет команд"
        return f"{self._name} (возраст: {self.get_age()} лет, команды: {commands_str})"


class DomesticAnimal(Animal):
    """Класс для домашних животных"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._type = "домашнее"
    
    @property
    def type(self) -> str:
        """Тип животного"""
        return self._type


class PackAnimal(Animal):
    """Класс для вьючных животных"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._type = "вьючное"
    
    @property
    def type(self) -> str:
        """Тип животного"""
        return self._type


# Домашние животные
class Dog(DomesticAnimal):
    """Класс для собак"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "собака"


class Cat(DomesticAnimal):
    """Класс для кошек"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "кошка"


class Hamster(DomesticAnimal):
    """Класс для хомяков"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "хомяк"


# Вьючные животные
class Horse(PackAnimal):
    """Класс для лошадей"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "лошадь"


class Camel(PackAnimal):
    """Класс для верблюдов"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "верблюд"


class Donkey(PackAnimal):
    """Класс для ослов"""
    
    def __init__(self, name: str, birth_date: date):
        super().__init__(name, birth_date)
        self._animal_type = "осел"

