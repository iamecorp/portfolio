-- Задание 10: Удаление верблюдов и объединение лошадей и ослов

USE `Друзья человека`;

-- Удаление верблюдов из таблицы camels
DELETE FROM camels;

-- Создание объединенной таблицы для лошадей и ослов
CREATE TABLE IF NOT EXISTS horses_and_donkeys (
    id INT PRIMARY KEY AUTO_INCREMENT,
    pack_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    animal_type ENUM('horse', 'donkey') NOT NULL,
    FOREIGN KEY (pack_animal_id) REFERENCES pack_animals(id) ON DELETE CASCADE
);

-- Перенос данных из таблицы horses
INSERT INTO horses_and_donkeys (pack_animal_id, name, birth_date, commands, animal_type)
SELECT pack_animal_id, name, birth_date, commands, 'horse' as animal_type
FROM horses;

-- Перенос данных из таблицы donkeys
INSERT INTO horses_and_donkeys (pack_animal_id, name, birth_date, commands, animal_type)
SELECT pack_animal_id, name, birth_date, commands, 'donkey' as animal_type
FROM donkeys;

-- Просмотр объединенной таблицы
SELECT * FROM horses_and_donkeys;

