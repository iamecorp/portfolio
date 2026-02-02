from pyhdfs import HdfsClient
import pandas as pd
import os

# Настройки HDFS
HDFS_HOST = os.getenv('HDFS_HOST', 'localhost')
HDFS_PORT = os.getenv('HDFS_PORT', '9870')
HDFS_USER = os.getenv('HDFS_USER', 'hadoop')

try:
    # Подключение к HDFS
    client = HdfsClient(hosts=f'{HDFS_HOST}:{HDFS_PORT}', user_name=HDFS_USER)
    
    # Путь к файлу в HDFS
    hdfs_path = '/user/weather/weather_data.csv'
    
    # Читаем файл из HDFS
    with client.open(hdfs_path) as f:
        df = pd.read_csv(f)
    
    # Сохраняем локально
    df.to_csv('weather_data_from_hdfs.csv', index=False)
    print(f"Файл выгружен из HDFS: {hdfs_path}")
    print(f"Сохранен локально: weather_data_from_hdfs.csv")
    print(f"Записей: {len(df)}")
    print(df.head())
    
except Exception as e:
    print(f"Ошибка подключения к HDFS: {e}")
    print("Используем локальную имитацию...")
    
    # Альтернатива: читаем из локальной папки
    if os.path.exists('hdfs_storage/weather_data.csv'):
        df = pd.read_csv('hdfs_storage/weather_data.csv')
        df.to_csv('weather_data_from_hdfs.csv', index=False)
        print("Файл выгружен из hdfs_storage/")
        print(f"Записей: {len(df)}")
    else:
        print("Файл не найден!")

