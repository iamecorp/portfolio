from pyhdfs import HdfsClient
import pandas as pd
import os

# Настройки HDFS (замени на свои)
HDFS_HOST = os.getenv('HDFS_HOST', 'localhost')
HDFS_PORT = os.getenv('HDFS_PORT', '9870')
HDFS_USER = os.getenv('HDFS_USER', 'hadoop')

try:
    # Подключение к HDFS
    client = HdfsClient(hosts=f'{HDFS_HOST}:{HDFS_PORT}', user_name=HDFS_USER)
    
    # Читаем данные
    df = pd.read_csv('weather_data.csv')
    
    # Сохраняем в HDFS
    hdfs_path = '/user/weather/weather_data.csv'
    
    # Создаем директорию если нет
    try:
        client.mkdirs('/user/weather')
    except:
        pass
    
    # Записываем файл
    with open('weather_data.csv', 'rb') as f:
        client.create(hdfs_path, f.read(), overwrite=True)
    
    print(f"Файл сохранен в HDFS: {hdfs_path}")
    
except Exception as e:
    print(f"Ошибка подключения к HDFS: {e}")
    print("Если HDFS не установлен, используй локальную файловую систему")
    
    # Альтернатива: сохранить в локальную папку (имитация HDFS)
    os.makedirs('hdfs_storage', exist_ok=True)
    df.to_csv('hdfs_storage/weather_data.csv', index=False)
    print("Файл сохранен в hdfs_storage/weather_data.csv (локальная имитация)")

