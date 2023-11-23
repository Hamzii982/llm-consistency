from src.llm.LanguageModel import LanguageModel


class Settings:

    def __init__(self, model: str, incremental_prompting=False, check_fixes=True, max_attempts: int = 5):
        self.llm = LanguageModel(model, incremental_prompting, check_fixes, max_attempts)
        self.incremental_prompting = incremental_prompting
