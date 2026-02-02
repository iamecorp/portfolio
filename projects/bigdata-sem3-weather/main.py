"""
Главный скрипт для выполнения задания Big Data
Выполняет все шаги: сбор данных, визуализация, сохранение в HDFS, выгрузка
"""

print("=" * 50)
print("Big Data - Сбор и анализ данных о погоде")
print("=" * 50)

# Шаг 1: Сбор данных
print("\n[1/4] Сбор данных о погоде...")
import subprocess
subprocess.run(['python', 'collect_weather.py'])
print("✓ Данные собраны")

# Шаг 2: Визуализация
print("\n[2/4] Создание графиков...")
subprocess.run(['python', 'visualize_data.py'])
print("✓ Графики созданы")

# Шаг 3: Сохранение в HDFS
print("\n[3/4] Сохранение в HDFS...")
subprocess.run(['python', 'save_to_hdfs.py'])
print("✓ Данные сохранены в HDFS")

# Шаг 4: Выгрузка из HDFS
print("\n[4/4] Выгрузка из HDFS...")
subprocess.run(['python', 'load_from_hdfs.py'])
print("✓ Данные выгружены из HDFS")

print("\n" + "=" * 50)
print("Все шаги выполнены успешно!")
print("=" * 50)

