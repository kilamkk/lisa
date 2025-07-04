import sys
import os
import json
import tempfile
from behaviour import Behaviour

def agent_worker(config):
    agent = Behaviour(config)
    def action_func(action):
        print(f"Агент выполняет действие: {action['name']}")
    agent.run_loop(action_func)

def get_data_file_path(filename):
    # Если запущено из скомпилированного бинарника
    if getattr(sys, 'frozen', False):
        # Путь к временной директории с распакованными ресурсами
        base_path = sys._MEIPASS
    else:
        # Путь к директории исходного кода
        base_path = os.path.dirname(os.path.abspath(__file__))
    
    return os.path.join(base_path, filename)

def main():
    config_path = get_data_file_path('agent_config.json')
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"Файл конфига не найден")
        sys.exit(1)
    agent_worker(config)

if __name__ == "__main__":
    main()
