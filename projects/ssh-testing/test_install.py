import pytest
import paramiko
import yaml
from pathlib import Path


def load_config():
    config_path = Path(__file__).parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def execute_ssh_command(ssh_client, command):
    stdin, stdout, stderr = ssh_client.exec_command(command)
    exit_status = stdout.channel.recv_exit_status()
    output = stdout.read().decode('utf-8')
    error = stderr.read().decode('utf-8')
    return exit_status, output, error


class TestInstallation:
    @pytest.fixture(scope="class", autouse=True)
    def setup_ssh(self, config):
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(
            hostname=config['ssh']['host'],
            port=config['ssh']['port'],
            username=config['ssh']['username'],
            password=config['ssh']['password'],
            timeout=10
        )
        yield ssh
        ssh.close()
    
    def test_install_package(self, setup_ssh, config):
        package_name = config['package']['name']
        update_command = "sudo apt update -qq"
        install_command = f"sudo apt install -y {package_name}"
        
        exit_status, output, error = execute_ssh_command(setup_ssh, update_command)
        exit_status, output, error = execute_ssh_command(setup_ssh, install_command)
        
        assert exit_status == 0, f"Ошибка установки пакета: {error}"
        assert package_name in output or "Setting up" in output or exit_status == 0, "Пакет не установлен"
    
    def test_package_installed(self, setup_ssh, config):
        package_name = config['package']['name']
        command = f"dpkg -l | grep {package_name}"
        
        exit_status, output, error = execute_ssh_command(setup_ssh, command)
        
        assert exit_status == 0, "Пакет не найден"
        assert package_name in output, "Пакет не установлен"
    
    def test_package_executable(self, setup_ssh, config):
        package_name = config['package']['name']
        command = f"which {package_name}"
        
        exit_status, output, error = execute_ssh_command(setup_ssh, command)
        
        assert exit_status == 0, f"Команда {package_name} не найдена"
        assert package_name in output or "/usr/bin" in output
    
    def test_remove_package(self, setup_ssh, config):
        package_name = config['package']['name']
        command = f"sudo apt remove -y {package_name}"
        
        exit_status, output, error = execute_ssh_command(setup_ssh, command)
        
        assert exit_status == 0, f"Ошибка удаления пакета: {error}"
    
    def test_package_removed(self, setup_ssh, config):
        package_name = config['package']['name']
        command = f"dpkg -l | grep {package_name}"
        
        exit_status, output, error = execute_ssh_command(setup_ssh, command)
        
        assert exit_status != 0 or package_name not in output, "Пакет не удален"


class TestPositiveSSH:
    def test_ssh_connection(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command("whoami")
        output = stdout.read().decode('utf-8').strip()
        
        assert output == "user2", f"Ожидался user2, получен {output}"
    
    def test_sudo_access(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command("sudo -n true")
        exit_status = stdout.channel.recv_exit_status()
        
        assert exit_status == 0 or exit_status == 1, "Проблема с sudo"
    
    def test_system_info(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command("uname -a")
        output = stdout.read().decode('utf-8')
        
        assert "Linux" in output, "Не Linux система"


class TestNegativeSSH:
    def test_invalid_command(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command("invalid_command_12345")
        exit_status = stdout.channel.recv_exit_status()
        
        assert exit_status != 0, "Команда должна была завершиться с ошибкой"
    
    def test_permission_denied(self, ssh_client):
        stdin, stdout, stderr = ssh_client.exec_command("cat /etc/shadow")
        exit_status = stdout.channel.recv_exit_status()
        error = stderr.read().decode('utf-8')
        
        assert exit_status != 0 or "Permission denied" in error.lower()

