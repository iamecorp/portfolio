-- Задание 2: Создание функции hello() для приветствия в зависимости от времени суток

USE lesson_4;

DELIMITER //

DROP FUNCTION IF EXISTS hello//
CREATE FUNCTION hello()
RETURNS VARCHAR(50)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE current_hour INT;
    DECLARE greeting VARCHAR(50);
    
    -- Получаем текущий час
    SET current_hour = HOUR(NOW());
    
    -- Определяем приветствие в зависимости от времени суток
    IF current_hour >= 6 AND current_hour < 12 THEN
        SET greeting = 'Доброе утро';
    ELSEIF current_hour >= 12 AND current_hour < 18 THEN
        SET greeting = 'Добрый день';
    ELSEIF current_hour >= 18 AND current_hour < 24 THEN
        SET greeting = 'Добрый вечер';
    ELSE -- current_hour >= 0 AND current_hour < 6
        SET greeting = 'Доброй ночи';
    END IF;
    
    RETURN greeting;
END//

DELIMITER ;

-- Примеры использования:
-- SELECT hello();
-- SELECT hello() AS greeting, NOW() AS current_time;




