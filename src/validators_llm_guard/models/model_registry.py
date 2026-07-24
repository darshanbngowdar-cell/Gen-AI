from typing import Any, Dict

import language_tool_python
import torch
from transformers import pipeline

from validators_llm_guard.config import ConfigManager


class ModelRegistry:
    """
    Singleton registry that loads and caches
    all models/tools used by the validators.
    """

    _instance = None
    _cache: Dict[str, Any] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):

        if hasattr(self, "_initialized"):
            return

        self.config = ConfigManager()
        self.global_cfg = self.config.get("global")

        self._initialized = True

    ###########################################################

    def _device(self):

        device = self.global_cfg.get("device", "auto")

        if device == "cpu":
            return -1

        if device == "cuda":
            return 0

        return 0 if torch.cuda.is_available() else -1

    ###########################################################

    def get_model(self, key: str):

        if key in self._cache:
            return self._cache[key]

        #######################################################
        # Grammar
        #######################################################

        if key == "grammar":

            grammar_cfg = self.config.get("grammar")

            model = language_tool_python.LanguageTool(
                grammar_cfg.get("language", "en-US")
            )

        #######################################################
        # Topic Restriction
        #######################################################

        elif key == "topic_restriction":

            cfg = self.config.get("topic_restriction")

            model = pipeline(
                task="zero-shot-classification",
                model=cfg["model_name"],
                device=self._device(),
            )

        #######################################################
        # Abusive Language / Prompt Injection / Jailbreak
        #######################################################

        else:

            cfg = self.config.get(key)

            model = pipeline(
                task="text-classification",
                model=cfg["model_name"],
                tokenizer=cfg["model_name"],
                truncation=True,
                max_length=self.global_cfg.get(
                    "max_length",
                    512,
                ),
                device=self._device(),
            )

        self._cache[key] = model

        return model

    ###########################################################

    def is_loaded(self, key: str):

        return key in self._cache

    ###########################################################

    def loaded_models(self):

        return list(self._cache.keys())

    ###########################################################

    def clear(self):

        self._cache.clear()