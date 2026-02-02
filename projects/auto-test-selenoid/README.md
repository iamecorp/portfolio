# Автоматизация тестирования. Урок 8. Selenoid

## Запуск тестов

1. Установить зависимости:
```bash
pip install -r requirements.txt
```

2. Запустить Selenoid:
```bash
docker-compose up -d
```

3. Запустить тестовое приложение:
```bash
cd test-app
python -m http.server 8080
```

4. Запустить тесты через Selenoid:
```bash
pytest --selenoid -v --alluredir=allure-results
```

5. Просмотреть Allure отчет:
```bash
allure serve allure-results
```

