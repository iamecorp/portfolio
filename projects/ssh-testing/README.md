# SSH Testing Project

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
docker-compose up -d
```

Подождать 10-15 секунд, затем:

```bash
pytest -v
```

## Структура

- `config.yaml` - конфигурация
- `conftest.py` - фикстуры pytest
- `test_install.py` - тесты
- `docker-compose.yml` - Docker конфигурация
- `Dockerfile` - образ с SSH
- `logs/` - системные логи

