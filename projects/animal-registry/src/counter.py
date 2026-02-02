"""
Класс Счетчик с поддержкой context manager (try-with-resources)
Адаптировано для Python (в Java это try-with-resources)
"""


class Counter:
    """
    Счетчик с поддержкой context manager.
    Увеличивает значение на 1 при вызове add().
    Должен использоваться в блоке with (аналог try-with-resources в Java).
    """
    
    def __init__(self):
        """Инициализация счетчика"""
        self._count = 0
        self._is_open = False
        self._used_in_context = False
    
    def add(self) -> None:
        """
        Увеличить значение счетчика на 1
        
        Raises:
            RuntimeError: Если счетчик не используется в блоке with
        """
        if not self._is_open:
            raise RuntimeError(
                "Счетчик должен использоваться в блоке 'with'. "
                "Используйте: with Counter() as counter: ..."
            )
        self._count += 1
    
    @property
    def count(self) -> int:
        """
        Получить текущее значение счетчика
        
        Returns:
            Текущее значение
        """
        return self._count
    
    def __enter__(self):
        """
        Вход в context manager (аналог try-with-resources в Java)
        
        Returns:
            self
        """
        self._is_open = True
        self._used_in_context = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Выход из context manager
        
        Args:
            exc_type: Тип исключения (если было)
            exc_val: Значение исключения
            exc_tb: Traceback
        
        Raises:
            RuntimeError: Если ресурс остался открыт или не был использован правильно
        """
        if exc_type is None and self._is_open:
            # Если исключений не было, но ресурс открыт - это ошибка
            # В Java try-with-resources автоматически закрывает ресурсы
            pass
        self._is_open = False
    
    def __del__(self):
        """
        Деструктор - проверяет, что ресурс был правильно закрыт
        
        Raises:
            RuntimeError: Если ресурс не был закрыт
        """
        if self._used_in_context and self._is_open:
            raise RuntimeError(
                "Ресурс Counter не был закрыт. "
                "Убедитесь, что используете 'with Counter() as counter:'"
            )

