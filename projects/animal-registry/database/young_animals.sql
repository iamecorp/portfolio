-- Задание 11: Создание таблицы "молодые животные" (1-3 года)

USE `Друзья человека`;

-- Создание таблицы для молодых животных
CREATE TABLE IF NOT EXISTS young_animals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    age_months INT NOT NULL,
    animal_type VARCHAR(50) NOT NULL,
    source_table VARCHAR(50) NOT NULL
);

-- Вставка молодых животных из всех таблиц (старше 1 года, но младше 3 лет)
-- Из таблицы dogs
INSERT INTO young_animals (name, birth_date, commands, age_months, animal_type, source_table)
SELECT 
    name,
    birth_date,
    commands,
    TIMESTAMPDIFF(MONTH, birth_date, CURDATE()) as age_months,
    'dog' as animal_type,
    'dogs' as source_table
FROM dogs
WHERE TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) >= 1 
  AND TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) < 3;

-- Из таблицы cats
INSERT INTO young_animals (name, birth_date, commands, age_months, animal_type, source_table)
SELECT 
    name,
    birth_date,
    commands,
    TIMESTAMPDIFF(MONTH, birth_date, CURDATE()) as age_months,
    'cat' as animal_type,
    'cats' as source_table
FROM cats
WHERE TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) >= 1 
  AND TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) < 3;

-- Из таблицы hamsters
INSERT INTO young_animals (name, birth_date, commands, age_months, animal_type, source_table)
SELECT 
    name,
    birth_date,
    commands,
    TIMESTAMPDIFF(MONTH, birth_date, CURDATE()) as age_months,
    'hamster' as animal_type,
    'hamsters' as source_table
FROM hamsters
WHERE TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) >= 1 
  AND TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) < 3;

-- Из таблицы horses_and_donkeys
INSERT INTO young_animals (name, birth_date, commands, age_months, animal_type, source_table)
SELECT 
    name,
    birth_date,
    commands,
    TIMESTAMPDIFF(MONTH, birth_date, CURDATE()) as age_months,
    animal_type as animal_type,
    'horses_and_donkeys' as source_table
FROM horses_and_donkeys
WHERE TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) >= 1 
  AND TIMESTAMPDIFF(YEAR, birth_date, CURDATE()) < 3;

-- Просмотр таблицы молодых животных
SELECT * FROM young_animals ORDER BY age_months;

