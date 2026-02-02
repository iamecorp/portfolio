-- Задание 7: Создание базы данных "Друзья человека"
CREATE DATABASE IF NOT EXISTS `Друзья человека`;
USE `Друзья человека`;

-- Задание 8: Создание таблиц с иерархией из диаграммы

-- Родительский класс: Животные
CREATE TABLE IF NOT EXISTS animals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Домашние животные
CREATE TABLE IF NOT EXISTS domestic_animals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    animal_id INT NOT NULL,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE
);

-- Вьючные животные
CREATE TABLE IF NOT EXISTS pack_animals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    animal_id INT NOT NULL,
    FOREIGN KEY (animal_id) REFERENCES animals(id) ON DELETE CASCADE
);

-- Низкоуровневые таблицы для домашних животных
CREATE TABLE IF NOT EXISTS dogs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    domestic_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (domestic_animal_id) REFERENCES domestic_animals(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS cats (
    id INT PRIMARY KEY AUTO_INCREMENT,
    domestic_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (domestic_animal_id) REFERENCES domestic_animals(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS hamsters (
    id INT PRIMARY KEY AUTO_INCREMENT,
    domestic_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (domestic_animal_id) REFERENCES domestic_animals(id) ON DELETE CASCADE
);

-- Низкоуровневые таблицы для вьючных животных
CREATE TABLE IF NOT EXISTS horses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    pack_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (pack_animal_id) REFERENCES pack_animals(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS camels (
    id INT PRIMARY KEY AUTO_INCREMENT,
    pack_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (pack_animal_id) REFERENCES pack_animals(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS donkeys (
    id INT PRIMARY KEY AUTO_INCREMENT,
    pack_animal_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    birth_date DATE NOT NULL,
    commands TEXT,
    FOREIGN KEY (pack_animal_id) REFERENCES pack_animals(id) ON DELETE CASCADE
);

