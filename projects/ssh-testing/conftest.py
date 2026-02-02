import pytest
import paramiko
import yaml
import os
from datetime import datetime
from pathlib import Path


def load_config():
    config_path = Path(__file__).parent / "config.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


@pytest.fixture(scope="session")
def config():
    return load_config()


@pytest.fixture(scope="function")
def ssh_client(config):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        ssh.connect(
            hostname=config['ssh']['host'],
            port=config['ssh']['port'],
            username=config['ssh']['username'],
            password=config['ssh']['password'],
            timeout=10
        )
        yield ssh
    finally:
        ssh.close()


@pytest.fixture(scope="function")
def step_start_time():
    return datetime.now()


@pytest.fixture(scope="function")
def log_dir(config):
    log_path = Path(config['test']['log_dir'])
    log_path.mkdir(exist_ok=True)
    return log_path


@pytest.fixture(scope="function", autouse=True)
def save_system_log(ssh_client, step_start_time, log_dir, config, request):
    step_name = request.node.name
    start_time_str = step_start_time.strftime("%Y-%m-%d %H:%M:%S")
    
    yield
    
    end_time = datetime.now()
    end_time_str = end_time.strftime("%Y-%m-%d %H:%M:%S")
    
    try:
        since_format = step_start_time.strftime("%Y-%m-%d %H:%M:%S")
        until_format = end_time.strftime("%Y-%m-%d %H:%M:%S")
        
        stdin, stdout, stderr = ssh_client.exec_command(
            f"journalctl --since '{since_format}' --until '{until_format}' --no-pager 2>/dev/null || dmesg | tail -50"
        )
        log_content = stdout.read().decode('utf-8')
        error_content = stderr.read().decode('utf-8')
        
        log_file = log_dir / f"{step_name}_system.log"
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write(f"Step: {step_name}\n")
            f.write(f"Start time: {start_time_str}\n")
            f.write(f"End time: {end_time_str}\n")
            f.write("=" * 80 + "\n")
            if log_content:
                f.write(log_content)
            if error_content:
                f.write("\nErrors:\n")
                f.write(error_content)
    except Exception as e:
        log_file = log_dir / f"{step_name}_system.log"
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write(f"Step: {step_name}\n")
            f.write(f"Error saving logs: {str(e)}\n")

