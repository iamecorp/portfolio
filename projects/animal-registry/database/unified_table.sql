-- Задание 12: Объединение всех таблиц в одну с сохранением полей принадлежности

USE `Друзья человека`;

-- Создание объединенной таблицы
CREATE TABLE IF NOT EXISTS all_animals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    animal_category ENUM('domestic', 'pack') NOT NULL,
    animal_type VARCHAR(50) NOT NULL,
    source_table VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Вставка данных из dogs
INSERT INTO all_animals (name, birth_date, commands, animal_category, animal_type, source_table)
SELECT name, birth_date, commands, 'domestic', 'dog', 'dogs' FROM dogs;

-- Вставка данных из cats
INSERT INTO all_animals (name, birth_date, commands, animal_category, animal_type, source_table)
SELECT name, birth_date, commands, 'domestic', 'cat', 'cats' FROM cats;

-- Вставка данных из hamsters
INSERT INTO all_animals (name, birth_date, commands, animal_category, animal_type, source_table)
SELECT name, birth_date, commands, 'domestic', 'hamster', 'hamsters' FROM hamsters;

-- Вставка данных из horses_and_donkeys
INSERT INTO all_animals (name, birth_date, commands, animal_category, animal_type, source_table)
SELECT name, birth_date, commands, 'pack', animal_type, 'horses_and_donkeys' FROM horses_and_donkeys;

-- Просмотр объединенной таблицы
SELECT * FROM all_animals ORDER BY animal_category, animal_type, name;

