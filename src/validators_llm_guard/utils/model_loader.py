from validators_llm_guard.models import ModelRegistry


class ModelLoader:
    """
    Compatibility wrapper.

    Delegates all model loading to ModelRegistry.
    """

    def __init__(self):

        self.registry = ModelRegistry()

    def load(self, model_key: str):

        return self.registry.get_model(model_key)