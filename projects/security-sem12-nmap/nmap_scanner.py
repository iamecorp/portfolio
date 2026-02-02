"""
Программа для сканирования с использованием nmap
Курс: Основы информационной безопасности. Урок 12. Семинар: Оценка и анализ защищённости
"""

import nmap
import sys
from datetime import datetime


class NmapScanner:
    """Класс для проведения сканирования с использованием nmap"""
    
    def __init__(self):
        """Инициализация сканера"""
        self.nm = nmap.PortScanner()
        self.scan_results = {}
    
    def scan_host(self, host, ports='1-1000', arguments='-sV'):
        """
        Сканирование одного хоста
        
        Args:
            host (str): IP-адрес или доменное имя хоста
            ports (str): Диапазон портов для сканирования (по умолчанию 1-1000)
            arguments (str): Дополнительные аргументы nmap (по умолчанию -sV для определения версий)
        
        Returns:
            dict: Результаты сканирования
        """
        try:
            print(f"\n{'='*60}")
            print(f"Сканирование хоста: {host}")
            print(f"Порты: {ports}")
            print(f"Аргументы: {arguments}")
            print(f"Время начала: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'='*60}\n")
            
            # Выполнение сканирования
            self.nm.scan(host, ports, arguments)
            
            # Сохранение результатов
            self.scan_results[host] = {
                'scan_info': self.nm.scaninfo(),
                'host_info': self.nm[host] if host in self.nm.all_hosts() else None,
                'all_hosts': self.nm.all_hosts(),
                'command_line': self.nm.command_line()
            }
            
            return self.scan_results[host]
            
        except nmap.PortScannerError as e:
            print(f"Ошибка nmap: {e}")
            return None
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            return None
    
    def scan_multiple_hosts(self, hosts, ports='1-1000', arguments='-sV'):
        """
        Сканирование нескольких хостов
        
        Args:
            hosts (list): Список IP-адресов или доменных имен
            ports (str): Диапазон портов для сканирования
            arguments (str): Дополнительные аргументы nmap
        
        Returns:
            dict: Результаты сканирования всех хостов
        """
        results = {}
        for host in hosts:
            result = self.scan_host(host, ports, arguments)
            if result:
                results[host] = result
        return results
    
    def scan_network(self, network, ports='1-1000', arguments='-sV'):
        """
        Сканирование сети (CIDR нотация)
        
        Args:
            network (str): Сеть в формате CIDR (например, 192.168.1.0/24)
            ports (str): Диапазон портов для сканирования
            arguments (str): Дополнительные аргументы nmap
        
        Returns:
            dict: Результаты сканирования сети
        """
        return self.scan_host(network, ports, arguments)
    
    def print_results(self, host=None):
        """
        Вывод результатов сканирования
        
        Args:
            host (str): Хост для вывода результатов (если None, выводит все)
        """
        if host and host in self.scan_results:
            self._print_host_results(host)
        elif host is None:
            for host in self.scan_results:
                self._print_host_results(host)
        else:
            print(f"Результаты для хоста {host} не найдены")
    
    def _print_host_results(self, host):
        """Внутренний метод для вывода результатов одного хоста"""
        if host not in self.scan_results:
            return
        
        result = self.scan_results[host]
        
        print(f"\n{'='*60}")
        print(f"РЕЗУЛЬТАТЫ СКАНИРОВАНИЯ: {host}")
        print(f"{'='*60}")
        
        # Команда nmap
        if 'command_line' in result and result['command_line']:
            print(f"\nКоманда nmap: {result['command_line']}")
        
        # Информация о сканировании
        if 'scan_info' in result:
            print(f"\nИнформация о сканировании:")
            for key, value in result['scan_info'].items():
                print(f"  {key}: {value}")
        
        # Информация о хосте
        if result['host_info']:
            host_info = result['host_info']
            
            # Статус хоста
            if 'status' in host_info:
                status = host_info['status']
                print(f"\nСтатус хоста: {status.get('state', 'unknown')}")
                if 'reason' in status:
                    print(f"Причина: {status['reason']}")
            
            # Открытые порты
            if 'tcp' in host_info:
                print(f"\nОткрытые TCP порты:")
                for port in sorted(host_info['tcp'].keys()):
                    port_info = host_info['tcp'][port]
                    print(f"  Порт {port}:")
                    print(f"    Состояние: {port_info.get('state', 'unknown')}")
                    print(f"    Сервис: {port_info.get('name', 'unknown')}")
                    if 'product' in port_info:
                        print(f"    Продукт: {port_info['product']}")
                    if 'version' in port_info:
                        print(f"    Версия: {port_info['version']}")
                    if 'extrainfo' in port_info:
                        print(f"    Доп. информация: {port_info['extrainfo']}")
            
            if 'udp' in host_info:
                print(f"\nОткрытые UDP порты:")
                for port in sorted(host_info['udp'].keys()):
                    port_info = host_info['udp'][port]
                    print(f"  Порт {port}:")
                    print(f"    Состояние: {port_info.get('state', 'unknown')}")
                    print(f"    Сервис: {port_info.get('name', 'unknown')}")
        
        # Все найденные хосты (для сетевого сканирования)
        if 'all_hosts' in result and len(result['all_hosts']) > 1:
            print(f"\nНайдено хостов в сети: {len(result['all_hosts'])}")
            print(f"Список хостов: {', '.join(result['all_hosts'])}")
        
        print(f"\n{'='*60}\n")
    
    def export_results(self, filename='scan_results.txt'):
        """
        Экспорт результатов в файл
        
        Args:
            filename (str): Имя файла для сохранения результатов
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"Результаты сканирования nmap\n")
                f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"{'='*60}\n\n")
                
                for host in self.scan_results:
                    result = self.scan_results[host]
                    f.write(f"Хост: {host}\n")
                    f.write(f"{'='*60}\n")
                    
                    if 'command_line' in result and result['command_line']:
                        f.write(f"Команда: {result['command_line']}\n\n")
                    
                    if result['host_info']:
                        host_info = result['host_info']
                        if 'tcp' in host_info:
                            f.write("Открытые TCP порты:\n")
                            for port in sorted(host_info['tcp'].keys()):
                                port_info = host_info['tcp'][port]
                                f.write(f"  {port}: {port_info.get('name', 'unknown')} "
                                       f"({port_info.get('state', 'unknown')})\n")
                        f.write("\n")
                
            print(f"Результаты сохранены в файл: {filename}")
        except Exception as e:
            print(f"Ошибка при сохранении результатов: {e}")


def main():
    """Главная функция для демонстрации работы сканера"""
    print("="*60)
    print("Программа сканирования с использованием nmap")
    print("Курс: Основы информационной безопасности. Урок 12")
    print("="*60)
    
    scanner = NmapScanner()
    
    # Пример 1: Сканирование одного хоста
    print("\n[Пример 1] Сканирование одного хоста (localhost)")
    print("-" * 60)
    scanner.scan_host('127.0.0.1', ports='22,80,443,8080', arguments='-sV')
    scanner.print_results('127.0.0.1')
    
    # Пример 2: Сканирование популярных портов
    print("\n[Пример 2] Сканирование популярных портов")
    print("-" * 60)
    popular_ports = '22,23,25,53,80,110,143,443,3306,5432,8080'
    scanner.scan_host('127.0.0.1', ports=popular_ports, arguments='-sV -sC')
    scanner.print_results('127.0.0.1')
    
    # Экспорт результатов
    scanner.export_results('scan_results.txt')
    
    print("\n" + "="*60)
    print("Сканирование завершено!")
    print("="*60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nСканирование прервано пользователем")
        sys.exit(0)
    except Exception as e:
        print(f"\nКритическая ошибка: {e}")
        sys.exit(1)

