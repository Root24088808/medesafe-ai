import logging
import json

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def get_logger(name: str):
    return logging.getLogger(name)

def format_json(data: dict) -> str:
    return json.dumps(data, indent=2)
