-- Задание 1: Создание таблицы users_old и процедуры перемещения пользователя
-- Использование транзакции с выбором commit или rollback

USE lesson_4;

-- Создание таблицы users_old, аналогичной таблице users
DROP TABLE IF EXISTS users_old;
CREATE TABLE users_old (
    id BIGINT UNSIGNED NOT NULL,
    firstname VARCHAR(50),
    lastname VARCHAR(50) COMMENT 'Фамилия',
    email VARCHAR(120) UNIQUE,
    PRIMARY KEY (id)
) ENGINE=ARCHIVE;

-- Процедура для перемещения пользователя из users в users_old
-- Использование транзакции с выбором commit или rollback
DELIMITER //

DROP PROCEDURE IF EXISTS move_user_to_old//
CREATE PROCEDURE move_user_to_old(
    IN user_id BIGINT UNSIGNED,
    IN should_commit BOOLEAN
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;
    
    -- Начало транзакции
    START TRANSACTION;
    
    -- Проверка существования пользователя
    IF NOT EXISTS (SELECT 1 FROM users WHERE id = user_id) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Пользователь с указанным ID не найден';
    END IF;
    
    -- Вставка пользователя в users_old
    INSERT INTO users_old (id, firstname, lastname, email)
    SELECT id, firstname, lastname, email
    FROM users
    WHERE id = user_id;
    
    -- Удаление пользователя из users
    DELETE FROM users
    WHERE id = user_id;
    
    -- Выбор: commit или rollback
    IF should_commit THEN
        COMMIT;
        SELECT CONCAT('Пользователь с ID ', user_id, ' успешно перемещен в users_old') AS result;
    ELSE
        ROLLBACK;
        SELECT CONCAT('Транзакция отменена. Пользователь с ID ', user_id, ' не перемещен') AS result;
    END IF;
    
END//

DELIMITER ;

-- Примеры использования:
-- Переместить пользователя с ID=1 и зафиксировать изменения:
-- CALL move_user_to_old(1, TRUE);

-- Переместить пользователя с ID=2, но отменить изменения (rollback):
-- CALL move_user_to_old(2, FALSE);




