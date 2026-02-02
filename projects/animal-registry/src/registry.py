"""
Реестр домашних животных с меню и функционалом
"""

from datetime import date
from typing import List, Optional
from animal import (
    Animal, Dog, Cat, Hamster, Horse, Camel, Donkey
)
from counter import Counter


class AnimalRegistry:
    """Реестр животных с меню и функционалом"""
    
    def __init__(self):
        """Инициализация реестра"""
        self._animals: List[Animal] = []
        self._counter = Counter()
    
    def add_animal(self, animal: Animal, use_counter: bool = True) -> bool:
        """
        Завести новое животное (задание 14.1)
        
        Args:
            animal: Объект животного
            use_counter: Использовать ли счетчик
        
        Returns:
            True если успешно добавлено, False если ошибка
        """
        try:
            if use_counter:
                # Использование счетчика в блоке with (аналог try-with-resources)
                with self._counter as counter:
                    # Проверка, что все поля заполнены
                    if not animal.name or not animal.birth_date:
                        print("Ошибка: Не все поля заполнены!")
                        return False
                    
                    self._animals.append(animal)
                    counter.add()
                    print(f"✓ Животное {animal.name} успешно добавлено в реестр!")
                    print(f"  Счетчик животных: {counter.count}")
                    return True
            else:
                if not animal.name or not animal.birth_date:
                    print("Ошибка: Не все поля заполнены!")
                    return False
                self._animals.append(animal)
                print(f"✓ Животное {animal.name} успешно добавлено в реестр!")
                return True
        except RuntimeError as e:
            print(f"Ошибка счетчика: {e}")
            return False
    
    def determine_animal_class(self, animal_type: str, name: str, birth_date: date) -> Optional[Animal]:
        """
        Определить животное в правильный класс (задание 14.2)
        
        Args:
            animal_type: Тип животного (dog, cat, hamster, horse, camel, donkey)
            name: Имя животного
            birth_date: Дата рождения
        
        Returns:
            Объект животного или None
        """
        animal_type_lower = animal_type.lower()
        
        if animal_type_lower == "dog" or animal_type_lower == "собака":
            return Dog(name, birth_date)
        elif animal_type_lower == "cat" or animal_type_lower == "кошка":
            return Cat(name, birth_date)
        elif animal_type_lower == "hamster" or animal_type_lower == "хомяк":
            return Hamster(name, birth_date)
        elif animal_type_lower == "horse" or animal_type_lower == "лошадь":
            return Horse(name, birth_date)
        elif animal_type_lower == "camel" or animal_type_lower == "верблюд":
            return Camel(name, birth_date)
        elif animal_type_lower == "donkey" or animal_type_lower == "осел":
            return Donkey(name, birth_date)
        else:
            print(f"Неизвестный тип животного: {animal_type}")
            return None
    
    def show_commands(self, animal_name: str) -> None:
        """
        Увидеть список команд, которое выполняет животное (задание 14.3)
        
        Args:
            animal_name: Имя животного
        """
        animal = self._find_animal(animal_name)
        if animal:
            commands = animal.get_commands()
            if commands:
                print(f"Команды для {animal_name}: {', '.join(commands)}")
            else:
                print(f"У {animal_name} пока нет команд")
        else:
            print(f"Животное {animal_name} не найдено в реестре")
    
    def train_animal(self, animal_name: str, command: str) -> None:
        """
        Обучить животное новым командам (задание 14.4)
        
        Args:
            animal_name: Имя животного
            command: Новая команда
        """
        animal = self._find_animal(animal_name)
        if animal:
            animal.add_command(command)
            print(f"✓ {animal_name} обучен команде: {command}")
        else:
            print(f"Животное {animal_name} не найдено в реестре")
    
    def show_all(self) -> None:
        """Показать всех животных в реестре"""
        if not self._animals:
            print("Реестр пуст")
            return
        
        print("\n" + "="*60)
        print("РЕЕСТР ЖИВОТНЫХ")
        print("="*60)
        
        for i, animal in enumerate(self._animals, 1):
            print(f"{i}. {animal}")
        
        print("="*60)
        print(f"Всего животных: {len(self._animals)}")
        print(f"Счетчик: {self._counter.count}")
    
    def _find_animal(self, name: str) -> Optional[Animal]:
        """
        Найти животное по имени
        
        Args:
            name: Имя животного
        
        Returns:
            Объект животного или None
        """
        for animal in self._animals:
            if animal.name.lower() == name.lower():
                return animal
        return None
    
    def get_menu(self) -> str:
        """
        Получить меню навигации (задание 14.5)
        
        Returns:
            Строка с меню
        """
        return """
╔══════════════════════════════════════════════════════════╗
║          РЕЕСТР ДОМАШНИХ ЖИВОТНЫХ                       ║
╠══════════════════════════════════════════════════════════╣
║  1. Завести новое животное                               ║
║  2. Показать всех животных                               ║
║  3. Показать команды животного                           ║
║  4. Обучить животное новой команде                       ║
║  5. Выход                                                 ║
╚══════════════════════════════════════════════════════════╝
"""

