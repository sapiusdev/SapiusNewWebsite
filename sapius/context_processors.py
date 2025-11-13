import json
from pathlib import Path

def config(request):
    config_path = Path(__file__).resolve().parent / 'config.json'
    with open(config_path, 'r') as f:
        config_data = json.load(f)
    return config_data