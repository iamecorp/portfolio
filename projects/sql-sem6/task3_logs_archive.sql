-- Задание 3* (опционально): Создание таблицы logs типа Archive
-- При каждом создании записи в таблицах users, communities и messages
-- в таблицу logs помещается время и дата создания записи, название таблицы, идентификатор первичного ключа

USE lesson_4;

-- Создание таблицы logs типа Archive
DROP TABLE IF EXISTS logs;
CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    created_at DATETIME DEFAULT NOW(),
    table_name VARCHAR(50) NOT NULL,
    record_id BIGINT UNSIGNED NOT NULL
) ENGINE=ARCHIVE;

-- Триггер для таблицы users
DELIMITER //

DROP TRIGGER IF EXISTS users_after_insert//
CREATE TRIGGER users_after_insert
AFTER INSERT ON users
FOR EACH ROW
BEGIN
    INSERT INTO logs (table_name, record_id, created_at)
    VALUES ('users', NEW.id, NOW());
END//

-- Триггер для таблицы communities
DROP TRIGGER IF EXISTS communities_after_insert//
CREATE TRIGGER communities_after_insert
AFTER INSERT ON communities
FOR EACH ROW
BEGIN
    INSERT INTO logs (table_name, record_id, created_at)
    VALUES ('communities', NEW.id, NOW());
END//

-- Триггер для таблицы messages
DROP TRIGGER IF EXISTS messages_after_insert//
CREATE TRIGGER messages_after_insert
AFTER INSERT ON messages
FOR EACH ROW
BEGIN
    INSERT INTO logs (table_name, record_id, created_at)
    VALUES ('messages', NEW.id, NOW());
END//

DELIMITER ;

-- Примеры проверки работы триггеров:
-- INSERT INTO users (firstname, lastname, email) VALUES ('Test', 'User', 'test@example.com');
-- INSERT INTO communities (name) VALUES ('test_community');
-- INSERT INTO messages (from_user_id, to_user_id, body) VALUES (1, 2, 'Test message');
-- SELECT * FROM logs ORDER BY created_at DESC;




