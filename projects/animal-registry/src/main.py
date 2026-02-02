"""
Главная программа-реестр домашних животных
Реализует навигацию по меню (задание 14.5)
"""

from datetime import date
from registry import AnimalRegistry


def parse_date(date_str: str) -> date:
    """
    Парсинг даты из строки
    
    Args:
        date_str: Строка в формате YYYY-MM-DD
    
    Returns:
        Объект date
    """
    try:
        year, month, day = map(int, date_str.split('-'))
        return date(year, month, day)
    except ValueError:
        raise ValueError("Неверный формат даты. Используйте YYYY-MM-DD")


def main():
    """Главная функция программы"""
    registry = AnimalRegistry()
    
    print("Добро пожаловать в систему учета питомника 'Друзья человека'!")
    
    while True:
        print(registry.get_menu())
        choice = input("Выберите действие (1-5): ").strip()
        
        if choice == "1":
            # Завести новое животное
            print("\n--- Завести новое животное ---")
            print("Доступные типы: dog, cat, hamster, horse, camel, donkey")
            animal_type = input("Введите тип животного: ").strip()
            
            name = input("Введите имя животного: ").strip()
            if not name:
                print("Ошибка: Имя не может быть пустым!")
                continue
            
            date_str = input("Введите дату рождения (YYYY-MM-DD): ").strip()
            try:
                birth_date = parse_date(date_str)
            except ValueError as e:
                print(f"Ошибка: {e}")
                continue
            
            # Определить животное в правильный класс
            animal = registry.determine_animal_class(animal_type, name, birth_date)
            if animal:
                # Добавить начальные команды (опционально)
                commands_input = input("Введите начальные команды через запятую (или Enter для пропуска): ").strip()
                if commands_input:
                    for cmd in commands_input.split(','):
                        animal.add_command(cmd.strip())
                
                # Завести животное
                registry.add_animal(animal)
            else:
                print("Не удалось создать животное")
        
        elif choice == "2":
            # Показать всех животных
            registry.show_all()
        
        elif choice == "3":
            # Показать команды животного
            print("\n--- Показать команды животного ---")
            name = input("Введите имя животного: ").strip()
            registry.show_commands(name)
        
        elif choice == "4":
            # Обучить животное новой команде
            print("\n--- Обучить животное новой команде ---")
            name = input("Введите имя животного: ").strip()
            command = input("Введите новую команду: ").strip()
            if command:
                registry.train_animal(name, command)
            else:
                print("Ошибка: Команда не может быть пустой!")
        
        elif choice == "5":
            # Выход
            print("\nДо свидания!")
            break
        
        else:
            print("Неверный выбор! Пожалуйста, выберите от 1 до 5.")
        
        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()

