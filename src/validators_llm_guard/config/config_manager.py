from pathlib import Path
from typing import Any, Dict

import yaml


class ConfigManager:
    """
    Singleton configuration manager.

    Loads config.yaml only once and provides access
    to the configuration.
    """

    _instance = None
    _config = None

    def __new__(cls):

        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):

        if self._config is None:

            config_path = (
                Path(__file__).resolve().parent / "config.yaml"
            )

            with open(config_path, "r", encoding="utf-8") as file:
                self._config = yaml.safe_load(file)

    def get(self, section: str) -> Dict[str, Any]:

        if section not in self._config:
            raise KeyError(f"Configuration '{section}' not found.")

        return self._config[section]

    def all(self) -> Dict[str, Any]:

        return self._config