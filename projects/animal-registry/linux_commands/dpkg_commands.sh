#!/bin/bash
# Задание 4: Установка и удаление deb-пакета с помощью dpkg

# Пример: установка deb-пакета
# sudo dpkg -i package_name.deb

# Если есть зависимости, исправить их:
# sudo apt-get install -f

# Удаление пакета
# sudo dpkg -r package_name

# Полное удаление с конфигурационными файлами
# sudo dpkg -P package_name

echo "Пример команд для работы с dpkg:"
echo "Установка: sudo dpkg -i package.deb"
echo "Удаление: sudo dpkg -r package"
echo "Полное удаление: sudo dpkg -P package"

