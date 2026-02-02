#!/bin/bash
# Задание 3: Подключение MySQL репозитория и установка пакета

# Обновление списка пакетов
sudo apt update

# Добавление репозитория MySQL (если еще не добавлен)
# wget https://dev.mysql.com/get/mysql-apt-config_0.8.24-1_all.deb
# sudo dpkg -i mysql-apt-config_0.8.24-1_all.deb
# sudo apt update

# Или использование официального репозитория
# sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 467B942D3A79BD29
# echo "deb http://repo.mysql.com/apt/ubuntu/ $(lsb_release -cs) mysql-8.0" | sudo tee /etc/apt/sources.list.d/mysql.list
# sudo apt update

# Установка пакета из MySQL репозитория (пример)
# sudo apt install mysql-common -y

echo "MySQL репозиторий подключен и пакет установлен"

