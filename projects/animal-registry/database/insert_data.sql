-- Задание 9: Заполнение низкоуровневых таблиц данными

USE `Друзья человека`;

-- Заполнение таблицы dogs (собаки)
INSERT INTO animals (name, birth_date) VALUES 
('Бобик', '2020-05-15'),
('Рекс', '2019-03-20'),
('Шарик', '2021-07-10');

INSERT INTO domestic_animals (animal_id) VALUES (1), (2), (3);

INSERT INTO dogs (domestic_animal_id, name, birth_date, commands) VALUES
(1, 'Бобик', '2020-05-15', 'Сидеть, Лежать, Голос'),
(2, 'Рекс', '2019-03-20', 'Сидеть, Лежать, Апорт, Фас'),
(3, 'Шарик', '2021-07-10', 'Сидеть, Дай лапу');

-- Заполнение таблицы cats (кошки)
INSERT INTO animals (name, birth_date) VALUES 
('Мурка', '2020-08-12'),
('Барсик', '2019-11-05'),
('Васька', '2022-01-20');

INSERT INTO domestic_animals (animal_id) VALUES (4), (5), (6);

INSERT INTO cats (domestic_animal_id, name, birth_date, commands) VALUES
(1, 'Мурка', '2020-08-12', 'Кис-кис, Есть'),
(2, 'Барсик', '2019-11-05', 'Кис-кис'),
(3, 'Васька', '2022-01-20', 'Кис-кис, Есть, Играть');

-- Заполнение таблицы hamsters (хомяки)
INSERT INTO animals (name, birth_date) VALUES 
('Хома', '2023-02-14'),
('Пушистик', '2022-09-30');

INSERT INTO domestic_animals (animal_id) VALUES (7), (8);

INSERT INTO hamsters (domestic_animal_id, name, birth_date, commands) VALUES
(1, 'Хома', '2023-02-14', 'Кушать'),
(2, 'Пушистик', '2022-09-30', 'Кушать, Бегать');

-- Заполнение таблицы horses (лошади)
INSERT INTO animals (name, birth_date) VALUES 
('Буцефал', '2018-06-10'),
('Вороной', '2019-04-25'),
('Скакун', '2020-09-15');

INSERT INTO pack_animals (animal_id) VALUES (9), (10), (11);

INSERT INTO horses (pack_animal_id, name, birth_date, commands) VALUES
(1, 'Буцефал', '2018-06-10', 'Шаг, Рысь, Галоп, Стоять'),
(2, 'Вороной', '2019-04-25', 'Шаг, Рысь, Галоп'),
(3, 'Скакун', '2020-09-15', 'Шаг, Рысь, Стоять');

-- Заполнение таблицы camels (верблюды)
INSERT INTO animals (name, birth_date) VALUES 
('Горбун', '2017-08-20'),
('Пустыня', '2018-12-05');

INSERT INTO pack_animals (animal_id) VALUES (12), (13);

INSERT INTO camels (pack_animal_id, name, birth_date, commands) VALUES
(1, 'Горбун', '2017-08-20', 'Встать, Лечь, Идти'),
(2, 'Пустыня', '2018-12-05', 'Встать, Лечь, Идти, Стоять');

-- Заполнение таблицы donkeys (ослы)
INSERT INTO animals (name, birth_date) VALUES 
('Иа', '2019-07-18'),
('Упрямец', '2020-03-22');

INSERT INTO pack_animals (animal_id) VALUES (14), (15);

INSERT INTO donkeys (pack_animal_id, name, birth_date, commands) VALUES
(1, 'Иа', '2019-07-18', 'Идти, Стоять, Нести'),
(2, 'Упрямец', '2020-03-22', 'Идти, Стоять');

