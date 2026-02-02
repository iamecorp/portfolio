import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Загружаем данные
df = pd.read_csv('weather_data.csv')
df['date'] = pd.to_datetime(df['date'])

# График 1: Изменение температуры в разных городах
plt.figure(figsize=(12, 6))
for city in df['city'].unique():
    city_data = df[df['city'] == city].sort_values('date')
    plt.plot(city_data['date'], city_data['temperature'], 
             label=city, marker='o', markersize=3)

plt.xlabel('Дата')
plt.ylabel('Температура (°C)')
plt.title('Изменение температуры в разных городах за месяц')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('temperature_changes.png', dpi=300)
print("График сохранен: temperature_changes.png")
plt.close()

# График 2: Распределение температуры
plt.figure(figsize=(10, 6))
df['temperature'].hist(bins=30, edgecolor='black')
plt.xlabel('Температура (°C)')
plt.ylabel('Частота')
plt.title('Распределение температуры')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('temperature_distribution.png', dpi=300)
print("График сохранен: temperature_distribution.png")
plt.close()

print("Визуализация завершена!")

