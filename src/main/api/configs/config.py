from pathlib import Path
from typing import Any

class Config:
    _istinstance = None
    _dictionary = {}

    def __new__(cls):
        if cls._istinstance is None:
            cls._istinstance = super(Config, cls).__new__(cls)

            config_path = Path(__file__).parents[4] / "resources" / "url.properties"

            if not config_path.exists():
                raise FileNotFoundError(f"Config path not found: {config_path}")

            with open(config_path, "r") as f:
                for line in f:
                    line = line.strip()
                    if "=" in line:
                        key, value = line.split("=")
                        cls._dictionary[key] = value

        return  cls._istinstance

    @staticmethod
    def fetch(key: str, default_value: Any = None) -> Any:
        return Config()._dictionary.get(key, default_value)
